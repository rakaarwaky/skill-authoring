# Data — skills shared

## Data Overview

The skill-design shared layer owns the value objects, constants, and error
types every skill-design feature layer reads. It holds no state of its own:
the shapes below are pure definitions that the capability and agent layers
consume, so they can be imported upward without pulling in any I/O.

The shared kernel today holds only the read-side, catalog, mutation,
constant, and error shapes listed in the requirements below. It does not own
the request/response envelopes (`SkillQuery`, `SkillsOp`, `SkillsRequest`,
`SkillsExitCode`, `SkillsResult`) — those belong to the design domain because
they carry the design aggregate's op vocabulary — and it does not own the
retired observability-domain value objects (`TraceRunDir`, `PhraseRow`,
`TraceDecision`, `ScanResult`, `SkillUsageItem`, the `TraceState*` status
machine, `GrokHome`) or the `TRACE_COLLECT_*` scan defaults; those were
removed together with the observability module.

## Data Requirements

### DT-SHARED-001: Skill read-side value objects

| Type |
| ---- |
| `SkillContent`, `SkillDescription`, `SkillName`, `CategoryName`, `ErrorMessage`, `SkillsJsonPayload`, `SkillRecord`, `SkillsRoot` |

Description: the read-side primitives for raw `SKILL.md` text, one-line descriptions, safe directory names, category names, formatted errors, the pure-data JSON global-skill payload, one discoverable skill record, and an explicit pack root.

### DT-SHARED-002: Discovery / catalog value objects

| Type |
| ---- |
| `CatalogReport`, `CatalogCheckResult`, `BM25FHit`, `DiscoveryMatch`, `DiscoveryResult`, `_Row` |

Description: the catalog rebuild result, the `catalog --check` drift result, the BM25F ranker's hit and legacy-int projection, the scored discovery match row, and the discovery result carrying the drift-fallback warning state.

### DT-SHARED-003: Mutation value objects

| Type |
| ---- |
| `MutationStep`, `MutationPlan`, `MutationOutcome` |

Description: one planned file operation, a pure pre-apply mutation plan that never writes, and the post-apply result carrying the step lines the mutation performed.

### DT-SHARED-004: Skill taxonomy constants

| Type |
| ---- |
| `NAME_MIN`, `NAME_MAX`, `NAME_RE`, `CATEGORY_DESCRIPTION_FILENAME`, `IGNORED_CATEGORY_DIRS`, `ARCHIVE_DIRNAME`, `CATALOG_FILENAME`, `DRIFT_WARNING`, `BM25F_SCORE_SCALE`, `ASSETS_MARKER_FILENAME`, `PACK_MARKER_FILENAME`, `EXIT_USAGE`, `EXIT_ISSUES_FOUND` |

Description: the naming budget and pattern, the category description file name, the category-skip set (including `.archive` and `.session`), the archive directory name, the catalog file name, the drift warning, the BM25F int-projection scale, the DM1/DM2 marker file names, and the usage/issue exit codes.

### DT-SHARED-005: Skill error types

| Type |
| ---- |
| `SkillsError`, `SkillsUsageError`, `SkillNotFoundError`, `CategoryNameError`, `MutationConflictError`, `SkillsRootError` |

Description: the skills exception hierarchy — the base `SkillsError` (default `exit_code` 2), a usage/arg error, a missing-skill error, a category-name error, a destination-conflict error, and a root-resolution error. The hierarchy is shared so no module defines its own subclass.

## Reference

| Artifact     | Purpose                                         |
| ------------ | ----------------------------------------------- |
| PRD          | Business goals, user stories, and scope         |
| Backlog      | Task tracking, epics, and implementation status |
| Roadmap      | Timeline, phasing, and dependencies             |
| Architecture | System boundaries, tech stack, and infra        |

Links: [PRD.md](../../../../../PRD.md), [BACKLOG.md](BACKLOG.md),
[ROADMAP.md](../../../../../ROADMAP.md),
[ARCHITECTURE.md](../../../../../ARCHITECTURE.md)
