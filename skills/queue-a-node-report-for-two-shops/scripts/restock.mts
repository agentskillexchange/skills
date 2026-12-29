// A frozen snapshot. Extra stock on one item can't fill a shortage on another.
type Item = { onHand: number, target: number }

export function restock(items: Item[]) {
  let units = 0
  for (const { onHand, target } of items) {
    if (![onHand, target].every(n => Number.isSafeInteger(n) && n >= 0)) {
      throw new Error("Expected whole, nonnegative units")
    }
    units += Math.max(0, target - onHand)
    if (!Number.isSafeInteger(units)) throw new Error("Invalid total")
  }
  return { units }
}
