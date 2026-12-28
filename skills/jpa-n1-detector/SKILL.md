---
name: "JPA N+1 Detector for Kotlin Spring Boot"
slug: jpa-n1-detector
description: "Detect and fix JPA N+1 queries in Kotlin Spring Boot codebases by inspecting entities, repositories, and service loops, then recommending fetch joins or batching."
category: "Code Quality & Review"
framework: "Claude Code"
verification: listed
source: https://github.com/AddyKim0419/kotlin-spring-production-skills
author: "AddyKim0419"
license: "MIT"
tags: [kotlin, spring-boot, jpa, hibernate, n-plus-one, code-review]
stars: 0
metadata:
  openclaw:
    emoji: "🔍"
---

# JPA N+1 Detector for Kotlin Spring Boot

## Overview

Find and fix JPA N+1 queries in Kotlin + Spring Boot codebases. The skill reads local entity, repository, and service code, identifies where a parent query is followed by per-row lazy-loading queries, and recommends a targeted fix for each site. It is documentation-only guidance: it reads local code only, runs no executable code of its own, and needs no network or credential access.

Upstream source: https://github.com/AddyKim0419/kotlin-spring-production-skills

## Features

- Detects the classic patterns: `findAll()` followed by lazy association access in a loop, `map { it.association }` over a list, and `EAGER` fetching that hides the extra queries.
- Distinguishes fully fetched code (DTO projections, single-entity lookups, or a `JOIN FETCH` / `@EntityGraph` that covers every association and nested path the code actually accesses) from batched/mitigated code (`@BatchSize`) and from real N+1 sites, so it does not flag false positives. A fetch plan that covers only some accessed associations is not safe: a graph fetching `customer` does not prevent N+1 when the mapper separately reads lazy `items`.
- Recommends the right fix per site: `JOIN FETCH` for a single association, `@EntityGraph` for reusable repository methods, `@BatchSize` for collections, and DTO projections for read-only list endpoints.
- Warns about the `MultipleBagFetchException` risk when fetch-joining two `List` collections, and about in-memory pagination when `JOIN FETCH` is combined with `Pageable`.

## Use Cases

- A list endpoint is slow and the SQL log shows one query for the parents plus one query per row for a lazy association such as `order.customer` or `post.comments`.
- Reviewing a pull request that adds a loop over entities and accesses a `@ManyToOne` or `@OneToMany` association inside it.
- Auditing a codebase before launch: grep for `findAll`, check fetch types on associations, and list every site that needs a fetch join, entity graph, or batch size.

## Installation

### Skill Installation (Recommended)

Once this entry is merged into the catalog, install it with the `skills` CLI. The CLI selects by the frontmatter display name, so pass the exact quoted name (version pinned to a known release):

```bash
npx skills@1.12.2 add agentskillexchange/skills --skill 'JPA N+1 Detector for Kotlin Spring Boot'
```

### Manual Installation

```bash
# Clone the repository
git clone https://github.com/agentskillexchange/skills.git

# Copy the skill to your skills directory
mkdir -p ~/.claude/skills
cp -r skills/skills/jpa-n1-detector ~/.claude/skills/
```

## Configuration

No configuration is required. The skill works from the local codebase: point it at the entities, repositories, and services to review. Optional checks that help confirm a finding are enabling SQL logging (`spring.jpa.show-sql=true` or Hibernate statistics) in a development profile and counting the queries issued for a list endpoint before and after a fix.

## How It Works

1. **Find candidate loops.** Search services and controllers for `findAll()`, `findBy...()` returning a list, and stream/`map` pipelines over entities.
2. **Check association access inside the loop.** For each entity in the loop, note accesses to lazy `@ManyToOne`, `@OneToMany`, or `@ManyToMany` associations. Each access outside a fetch plan triggers one extra query per row.
3. **Check the fetch plan, association by association.** A `JOIN FETCH` or `@EntityGraph` makes a site safe only for the associations and nested paths it actually covers; its mere presence is not an all-clear. If the loop or mapper also reads another lazy association (for example, the graph fetches `customer` but the mapper separately reads lazy `items`), that uncovered access is still an N+1 site. Classify each site as fully fetched (every accessed association covered, or a DTO projection), batched/mitigated (`@BatchSize` — a mitigation, not an automatic all-clear or a constant-query guarantee), or unsafe.
4. **Recommend a fix.** Pick the smallest change that removes the extra queries without changing results, and note any pagination or multiple-collection caveats.

## Examples

### Detecting the pattern

```kotlin
// N+1: one query for orders, then one per order for customer
val orders = orderRepository.findAll()
return orders.map { OrderSummary(it.id, it.customer.name, it.total) }
```

### Fix with JOIN FETCH

```kotlin
@Query("SELECT o FROM Order o JOIN FETCH o.customer")
fun findAllWithCustomer(): List<Order>
```

### Fix with @EntityGraph

```kotlin
@EntityGraph(attributePaths = ["customer"])
fun findAllByStatus(status: OrderStatus): List<Order>
```

### Fix collections with @BatchSize

```kotlin
@OneToMany(mappedBy = "post")
@BatchSize(size = 100)
val comments: MutableList<Comment> = mutableListOf()
```

`@BatchSize` mitigates rather than eliminates the extra queries: with a batch size of 100, eligible cold collections need additional selects once the number of owners exceeds 100. Treat such a site as batched/mitigated, not fully fetched.

### Read-only lists with DTO projections

```kotlin
@Query("SELECT new com.example.OrderSummary(o.id, c.name, o.total) " +
       "FROM Order o JOIN o.customer c")
fun findSummaries(): List<OrderSummary>
```

## Notes

- Do not fetch-join two `List` (bag) collections in one query; Hibernate throws `MultipleBagFetchException`. Use `Set` collections, separate queries, or `@BatchSize` instead.
- Combining `JOIN FETCH` on a collection with `Pageable` makes Hibernate paginate in memory and log a warning; fetch IDs first, then fetch the page by IDs.
- `FetchType.EAGER` does not fix N+1; it only moves the extra queries earlier. Prefer explicit fetch plans per query.
- Verify every fix by counting queries: enable Hibernate statistics or SQL logging in development. A fully fetched site should issue a constant number of queries as the row count grows. A batched/mitigated site will not: verify an explicit query budget on representative cold datasets, including sizes larger than the batch (for example, more than 100 owners at `@BatchSize(size = 100)`), and expect additional selects per batch.
