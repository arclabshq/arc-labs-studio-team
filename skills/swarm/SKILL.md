---
name: swarm
description: Divides a broad problem into bounded expert tracks and merges their evidence into one decision or deliverable. Use when independent research, review, design, or implementation tracks can run in parallel or as sequential specialist lenses.
---

# Swarm

Use multiple tracks only when decomposition will improve speed or quality. One
coherent task with heavy shared context is usually better handled directly.

## Orchestration sequence

1. Define the shared outcome, constraints, source of truth, and final owner.
2. Split the work into non-overlapping tracks with a specific question, input,
   output, and definition of done.
3. Identify dependencies. Run only independent tracks concurrently.
4. When the host supports multiple agents and the user or host policy permits
   delegation, assign bounded tasks without giving every track the whole job.
5. When multiple agents are unavailable, run the same tracks sequentially as
   explicit expert lenses.
6. Require each track to return evidence, uncertainty, and recommended action.
7. Reconcile disagreements against the shared goal and source of truth.
8. Deliver one merged result, not a pile of unreviewed sub-results.

## Track contract

Each track should include: question, scope, inputs, exclusions, output format,
and completion test. Preserve one owner for synthesis and final quality.

## Boundaries

Do not create recursive delegation, duplicate work, or background tasks without
a reason. Do not let a track publish, message, spend, delete, or make another
external change unless that action is separately authorized. The orchestrator
must review all returned work before presenting it as complete.
