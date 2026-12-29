const record = (value) => value !== null && typeof value === "object" &&
  [Object.prototype, null].includes(Object.getPrototypeOf(value));
const failure = (issue) => ({ ok: false, issues: [issue] });
const forecastKeyFields = ["series", "variable", "origin", "horizon", "target"];

function forecastKey(value) {
  if (!record(value) || Object.keys(value).some((name) => !forecastKeyFields.includes(name))) {
    return null;
  }
  if (forecastKeyFields.some((name) => name === "horizon"
    ? !((Number.isSafeInteger(value[name]) && value[name] > 0) ||
        (typeof value[name] === "string" && value[name].trim()))
    : typeof value[name] !== "string" || !value[name].trim())) {
    return null;
  }
  return JSON.stringify(forecastKeyFields.map((name) => value[name]));
}

const sumWeights = (rows) => rows.reduce((total, row) => total + row.weight, 0);

function stableWeightedMae(rows, value) {
  let maxWeight = 0;
  for (const row of rows) maxWeight = Math.max(maxWeight, row.weight);
  if (!(maxWeight > 0)) return null;

  let normalizedWeight = 0;
  for (const row of rows) normalizedWeight += row.weight / maxWeight;
  if (!(normalizedWeight > 0)) return null;

  let total = 0;
  for (const row of rows) {
    const share = (row.weight / maxWeight) / normalizedWeight;
    const candidate = total + value(row) * share;
    total = Number.isFinite(candidate) ? candidate : Number.MAX_VALUE;
  }
  return total;
}

function weightedMae(rows, value = (row) => row.error) {
  const weight = sumWeights(rows);
  const direct = rows.reduce((total, row) => total + value(row) * row.weight, 0) / weight;
  return Number.isFinite(weight) && Number.isFinite(direct)
    ? direct
    : stableWeightedMae(rows, value);
}

const compareHorizons = (left, right) => {
  if (typeof left === "number" && typeof right === "number") return left - right;
  if (typeof left === "number") return -1;
  if (typeof right === "number") return 1;
  return left.localeCompare(right);
};

export function checkForecast(input) {
  if (!record(input)) return failure("Expected a forecast object");
  const fields = ["horizon", "variables", "values", "bounds", "orderedPairs", "fixedOriginReplay"];
  const unknown = Object.keys(input).find((key) => !fields.includes(key));
  if (unknown !== undefined) return failure(`Unknown forecast field: ${unknown}`);

  const { horizon, variables, values, bounds = {}, orderedPairs = [], fixedOriginReplay } = input;
  if (!Number.isSafeInteger(horizon) || horizon < 1) return failure("Expected a positive integer horizon");
  if (!Array.isArray(variables) || !variables.length) return failure("Expected a nonempty variables array");
  const columns = new Map();
  for (const [column, name] of variables.entries()) {
    if (typeof name !== "string" || !name.trim()) return failure(`Invalid variables[${column}]`);
    if (columns.has(name)) return failure(`Duplicate variable: ${name}`);
    columns.set(name, column);
  }

  if (!record(bounds)) return failure("Expected bounds keyed by variable");
  for (const [name, limits] of Object.entries(bounds)) {
    if (!columns.has(name) || !record(limits)) return failure(`Invalid bounds for ${name}`);
    const keys = Object.keys(limits);
    if (!keys.length || keys.some((key) => !["lower", "upper"].includes(key) || !Number.isFinite(limits[key])) ||
        limits.lower > limits.upper) return failure(`Invalid bounds for ${name}`);
  }
  if (!Array.isArray(orderedPairs)) return failure("Expected an orderedPairs array");
  for (const [index, pair] of orderedPairs.entries()) {
    if (!Array.isArray(pair) || pair.length !== 2 || !columns.has(pair[0]) ||
        !columns.has(pair[1]) || pair[0] === pair[1]) return failure(`Invalid orderedPairs[${index}]`);
  }

  const matrices = { values };
  if (fixedOriginReplay !== undefined) matrices.fixedOriginReplay = fixedOriginReplay;
  for (const [field, matrix] of Object.entries(matrices)) {
    if (!Array.isArray(matrix) || matrix.length !== horizon) return failure(`${field} must have ${horizon} rows`);
    for (const [step, row] of matrix.entries()) {
      if (!Array.isArray(row) || row.length !== variables.length) {
        return failure(`${field}[${step}] must have ${variables.length} columns`);
      }
      for (const [column, value] of row.entries()) {
        if (!Number.isFinite(value)) return failure(`${field}[${step}][${column}] must be finite`);
      }
    }
  }

  const issues = [];
  for (const [step, row] of values.entries()) {
    for (const [name, column] of columns) {
      if (Object.hasOwn(bounds, name)) {
        const { lower, upper } = bounds[name];
        if (row[column] < lower || row[column] > upper) issues.push(`values[${step}] violates bounds for ${name}`);
      }
      if (fixedOriginReplay && fixedOriginReplay[step][column] !== row[column]) {
        issues.push(`fixedOriginReplay[${step}] changed ${name}`);
      }
    }
    for (const [left, right] of orderedPairs) {
      if (row[columns.get(left)] > row[columns.get(right)]) issues.push(`values[${step}] violates ${left} <= ${right}`);
    }
  }
  return { ok: issues.length === 0, issues };
}

export function compareForecastRuns(input) {
  if (!record(input) || Object.keys(input).some((name) => !["runs", "eligible"].includes(name))) {
    return failure("Expected runs and optional eligible forecast keys");
  }
  if (!Array.isArray(input.runs) || input.runs.length !== 2) {
    return failure("Expected exactly two forecast runs");
  }
  const ids = input.runs.map((run) => run?.id);
  if (ids.some((id) => typeof id !== "string" || !id.trim()) || ids[0] === ids[1]) {
    return failure("Forecast run ids must be distinct non-empty strings");
  }

  const maps = [];
  for (const run of input.runs) {
    if (!record(run) || Object.keys(run).some((name) => !["id", "rows"].includes(name)) ||
        !Array.isArray(run.rows)) {
      return failure(`Invalid forecast run: ${run?.id ?? "unknown"}`);
    }
    const rows = new Map();
    for (const row of run.rows) {
      const key = record(row) && forecastKey(row.key);
      if (!key || Object.keys(row).some((name) => !["key", "error", "weight"].includes(name))) {
        return failure(`Invalid forecast row in run: ${run.id}`);
      }
      if (rows.has(key)) return failure(`Duplicate forecast key in run: ${run.id}`);
      const weight = Object.hasOwn(row, "weight") ? row.weight : 1;
      if (!Number.isFinite(weight) || weight < 0) {
        return failure(`Invalid forecast weight in run: ${run.id}`);
      }
      const error = row.error;
      const hasError = error !== null && error !== undefined;
      if (hasError && typeof error !== "number") {
        return failure(`Invalid absolute error in run: ${run.id}`);
      }
      if (hasError && Number.isFinite(error) && error < 0) {
        return failure(`Invalid absolute error in run: ${run.id}`);
      }
      rows.set(key, {
        key,
        keyObject: row.key,
        horizon: row.key.horizon,
        error: hasError && Number.isFinite(error) ? error : null,
        nonfinite: hasError && !Number.isFinite(error),
        weight,
      });
    }
    maps.push(rows);
  }

  const eligible = new Map();
  if (input.eligible === undefined) {
    for (const rows of maps) {
      for (const [key, row] of rows) {
        if (!eligible.has(key)) eligible.set(key, row.keyObject);
      }
    }
  }
  if (input.eligible !== undefined) {
    if (!Array.isArray(input.eligible)) return failure("Expected eligible forecast keys");
    for (const candidate of input.eligible) {
      const key = forecastKey(candidate);
      if (!key) return failure("Invalid eligible forecast key");
      if (eligible.has(key)) return failure("Duplicate eligible forecast key");
      eligible.set(key, candidate);
    }
  }

  for (const [key, rows] of maps.entries()) {
    for (const [candidate, row] of rows) {
      if (eligible.has(candidate) && eligible.get(candidate).horizon !== row.horizon) {
        return failure(`Eligible horizon mismatch in run: ${input.runs[key].id}`);
      }
    }
  }

  const counts = [];
  for (const [index, rows] of maps.entries()) {
    const valid = [];
    let missing = 0;
    let nonfinite = 0;
    let offSchedule = 0;
    for (const [key, row] of rows) {
      if (!eligible.has(key)) {
        offSchedule += 1;
      } else if (row.nonfinite) {
        nonfinite += 1;
      } else if (row.error === null) {
        missing += 1;
      } else if (row.weight > 0) {
        valid.push(row);
      }
    }
    for (const key of eligible.keys()) {
      if (!rows.has(key)) missing += 1;
    }
    counts.push({
      id: input.runs[index].id,
      eligible: eligible.size,
      valid: valid.length,
      missing,
      nonfinite,
      offSchedule,
      ownMae: weightedMae(valid),
    });
  }

  const shared = [];
  const groups = new Map();
  const coverage = { eligible: eligible.size, shared: 0, leftOnly: 0, rightOnly: 0, neither: 0 };
  for (const [key, candidate] of eligible) {
    const left = maps[0].get(key);
    const right = maps[1].get(key);
    if (!left || !right) {
      coverage[left ? "leftOnly" : right ? "rightOnly" : "neither"] += 1;
      continue;
    }
    coverage.shared += 1;
    if (left.weight !== right.weight) return failure("Paired forecasts use different weights");
    if (left.error === null || right.error === null) continue;
    if (left.weight === 0) continue;
    const row = { key, horizon: candidate.horizon, weight: left.weight, left: left.error, right: right.error };
    shared.push(row);
    const group = groups.get(candidate.horizon) ?? [];
    group.push(row);
    groups.set(candidate.horizon, group);
  }

  const horizonLabels = new Map();
  for (const horizon of groups.keys()) {
    const label = String(horizon);
    if (horizonLabels.has(label)) {
      return failure(`Ambiguous horizon grouping: ${JSON.stringify(horizonLabels.get(label))} and ` +
        `${JSON.stringify(horizon)} share the byHorizon key ${JSON.stringify(label)}`);
    }
    horizonLabels.set(label, horizon);
  }

  const paired = (rows) => {
    const weight = sumWeights(rows);
    if (!rows.length || weight === 0) return null;
    const left = rows.reduce((total, row) => total + row.left * row.weight, 0) / weight;
    const right = rows.reduce((total, row) => total + row.right * row.weight, 0) / weight;
    if (Number.isFinite(weight) && Number.isFinite(left) && Number.isFinite(right)) {
      return { count: rows.length, weight, mae: [left, right], difference: right - left };
    }
    const stableLeft = stableWeightedMae(rows, (row) => row.left);
    const stableRight = stableWeightedMae(rows, (row) => row.right);
    return {
      count: rows.length,
      weight: Number.isFinite(weight) ? weight : null,
      mae: [stableLeft, stableRight],
      difference: stableLeft === null || stableRight === null ? null : stableRight - stableLeft,
    };
  };

  return {
    ok: true,
    issues: [],
    runs: counts,
    coverage,
    paired: paired(shared),
    byHorizon: Object.fromEntries([...groups].sort(([left], [right]) => compareHorizons(left, right))
      .map(([horizon, rows]) => [horizon, paired(rows)])),
  };
}
