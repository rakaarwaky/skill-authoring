# BACKLOG — skills shared

FRD: none
Architecture: [ARCHITECTURE.md](../../../../../ARCHITECTURE.md)
State: root § State Definitions
Health: root § State Definitions
Last Updated: 2026-12-05

## Progress Overview

`modules/shared` holds the skill-design shared kernel: pure-data value
objects, taxonomy constants, and the skills error hierarchy. Both required
doc files (DATA.md + BACKLOG.md) are present and current. The kernel holds
no I/O and no state; every feature layer imports from it.

## Backlog Status

### DT-SHARED-001: Skill read-side value objects

| Aspect      | Detail      |
| ----------- | ----------- |
| State       | Done        |
| Done        | Implemented |
| In Progress | None        |
| Risk        | None        |
| Updated     | 2026-12-05  |

`SkillContent`, `SkillDescription`, `SkillName`, `CategoryName`,
`ErrorMessage`, `SkillsJsonPayload`, `SkillRecord`, `SkillsRoot` defined in
`modules/shared/src/taxonomy_common_vo.py`.

### DT-SHARED-002: Discovery / catalog value objects

| Aspect      | Detail      |
| ----------- | ----------- |
| State       | Done        |
| Done        | Implemented |
| In Progress | None        |
| Risk        | None        |
| Updated     | 2026-12-05  |

`CatalogReport`, `CatalogCheckResult`, `BM25FHit`, `DiscoveryMatch`,
`DiscoveryResult`, `_Row` defined in `modules/shared/src/taxonomy_common_vo.py`.

### DT-SHARED-003: Mutation value objects

| Aspect      | Detail      |
| ----------- | ----------- |
| State       | Done        |
| Done        | Implemented |
| In Progress | None        |
| Risk        | None        |
| Updated     | 2026-12-05  |

`MutationStep`, `MutationPlan`, `MutationOutcome` defined in
`modules/shared/src/taxonomy_common_vo.py`.

### DT-SHARED-004: Skill taxonomy constants

| Aspect      | Detail      |
| ----------- | ----------- |
| State       | Done        |
| Done        | Implemented |
| In Progress | None        |
| Risk        | None        |
| Updated     | 2026-12-05  |

`NAME_MIN`, `NAME_MAX`, `NAME_RE`, `CATEGORY_DESCRIPTION_FILENAME`,
`IGNORED_CATEGORY_DIRS`, `ARCHIVE_DIRNAME`, `CATALOG_FILENAME`,
`DRIFT_WARNING`, `BM25F_SCORE_SCALE`, `ASSETS_MARKER_FILENAME`,
`PACK_MARKER_FILENAME`, `EXIT_USAGE`, `EXIT_ISSUES_FOUND` defined in
`modules/shared/src/taxonomy_common_constant.py`.

### DT-SHARED-005: Skill error hierarchy

| Aspect      | Detail      |
| ----------- | ----------- |
| State       | Done        |
| Done        | Implemented |
| In Progress | None        |
| Risk        | None        |
| Updated     | 2026-12-05  |

`SkillsError`, `SkillsUsageError`, `SkillNotFoundError`, `CategoryNameError`,
`MutationConflictError`, `SkillsRootError` defined in
`modules/shared/src/taxonomy_common_error.py`.

#### Removed — DT-SHARED-006 (was: Trace value objects + trace-collection defaults)

| Aspect      | Detail                                                |
| ----------- | ----------------------------------------------------- |
| State       | Removed (2026-11-27)                                  |
| Removed     | The trace-pipeline VOs (`TraceRunDir`, `PhraseRow`,   |
|             | `TraceDecision`, `ScanResult`, `SkillUsageItem`,      |
|             | `TraceState*`, `GrokHome`) and the `TRACE_COLLECT_*`  |
|             | scan defaults were dropped with the retired           |
|             | observability module; they no longer exist in the     |
|             | shared kernel.                                        |
| In Progress | None                                                  |
| Risk        | None                                                  |
| Updated     | 2026-12-05                                            |

## Reference

| Artifact     | Purpose                                    |
| ------------ | ------------------------------------------ |
| PRD          | Business goals and scope                   |
| Data         | Data requirements and shared value objects |
| Roadmap      | Timeline, phasing, and dependencies        |
| Architecture | System boundaries, tech stack, and infra   |

Links: [PRD.md](../../../../../PRD.md),
[DATA.md](DATA.md), [ROADMAP.md](../../../../../ROADMAP.md),
[ARCHITECTURE.md](../../../../../ARCHITECTURE.md)
