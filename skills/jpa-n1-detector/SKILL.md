---
name: "JPA N+1 Detector for Kotlin Spring Boot"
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
- Distinguishes safe code (DTO projections, `JOIN FETCH`, `@EntityGraph`, `@BatchSize`, single-entity lookups) from real N+1 sites so it does not flag false positives.
- Recommends the right fix per site: `JOIN FETCH` for a single association, `@EntityGraph` for reusable repository methods, `@BatchSize` for collections, and DTO projections for read-only list endpoints.
- Warns about the `MultipleBagFetchException` risk when fetch-joining two `List` collections, and about in-memory pagination when `JOIN FETCH` is combined with `Pageable`.

## Use Cases

- A list endpoint is slow and the SQL log shows one query for the parents plus one query per row for a lazy association such as `order.customer` or `post.comments`.
- Reviewing a pull request that adds a loop over entities and accesses a `@ManyToOne` or `@OneToMany` association inside it.
- Auditing a codebase before launch: grep for `findAll`, check fetch types on associations, and list every site that needs a fetch join, entity graph, or batch size.

## Installation

### Skill Installation (Recommended)

```bash
# Install via ClawHub
clawhub install jpa-n1-detector

# Or use the skills.sh CLI (cross-platform)
npx skills add agentskillexchange/skills --skill jpa-n1-detector
```

### Manual Installation

```bash
# Clone the repository
git clone https://github.com/agentskillexchange/skills.git

# Copy the skill to your skills directory
cp -r skills/skills/jpa-n1-detector ~/.claude/skills/
```

## Configuration

No configuration is required. The skill works from the local codebase: point it at the entities, repositories, and services to review. Optional checks that help confirm a finding are enabling SQL logging (`spring.jpa.show-sql=true` or Hibernate statistics) in a development profile and counting the queries issued for a list endpoint before and after a fix.

## How It Works

1. **Find candidate loops.** Search services and controllers for `findAll()`, `findBy...()` returning a list, and stream/`map` pipelines over entities.
2. **Check association access inside the loop.** For each entity in the loop, note accesses to lazy `@ManyToOne`, `@OneToMany`, or `@ManyToMany` associations. Each access outside a fetch plan triggers one extra query per row.
3. **Check the fetch plan.** Confirm whether the repository query already uses `JOIN FETCH`, `@EntityGraph`, a DTO projection, or whether the association has `@BatchSize`. If so, the site is safe.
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
- Verify every fix by counting queries: enable Hibernate statistics or SQL logging in development and confirm the list endpoint issues a constant number of queries as the row count grows.
