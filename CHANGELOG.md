# Changelog

This changelog shows the current release only.
Older releases are available as git tags on GitHub Releases.
## [0.1.0] - 2026-12-06

### Added

- *(tools)* Initial import of skill-authoring tools pack
- *(storage)* Relocate archive directory to user home (~/.agents/skills/.archive) (#11)
- *(storage)* Add sac export <namaskill> CLI command (#12)
- *(install)* Register skill-authoring-tools as MCP server by default (#13)
- *(mcp)* Add root_mcp_entry stdio entry at modules root
- *(mcp)* Add modules/root_mcp_entry.py entry, bin launcher, install.sh registration
- *(install)* Add sac and sam aliases for skill-authoring-cli and skill-authoring-mcp
- *(traces)* Fold sac pin state into usage.json and exclude pinned from retirement
- *(design)* Enforce strict SKILL.md body shape and frontmatter format in linter (#36)
- *(observability)* Move session storage to .session and exclude from scans (#50)
- *(linter)* Enforce strict template heading set in SKILL.md body (#51)
- *(linter)* Add FORBIDDEN_DEEP_HEADING rule to forbid H3+ in SKILL.md (#52)
- *(sac export)* Support .toml files in skill export (#55)
- *(sac export)* Include persona/ directory in skill export
- *(sac lint)* Add --path PATH to audit any skill pack

### Fixed

- *(shared/src)* Use domain-local request/response in aggregates
- *(skill-design)* Resolve AES607/AES610 for modules/mcp (#1)
- *(skill-design)* Align maintenance FR count with protocol count (AES609) (#2)
- *(skill-design)* Resolve AES201/AES203/AES501/AES504 violations in modules/shared (#3)
- *(skill-design)* Register bootstrap capability and add block banners (modules/storage) (#4)
- *(skill-design)* Resolve all aes-fix violations (AES302/AES501/AES504/AES603/AES706)
- *(skill-design)* Resolve AES203 unused imports while keeping AES501/AES504 clear
- *(skill-design)* Resolve AES403 domain-constant-in-capability
- *(skill-design)* Resolve external rule violations
- *(skill-design)* Resolve all external rule violations in FRD.md files
- *(common)* Resolve pack root to $HOME/.agents/skills (#9)
- *(storage)* Export skill to /home/raka/.agents/skills/.export/<namaskill>.md (#15)
- *(mcp)* Use input_schema for mcp 2.x Tool
- *(mcp)* Point bin/skill-authoring-mcp at main clone tools path
- *(aes)* Resolve all 45 AES architecture violations
- MCP adapter rendering, STATUS wiring, and typed tool schemas (#33)
- *(mcp)* Remove broken surface_mcp_stdio_server.py, use root_mcp_entry.py (#25)
- *(root)* Put module src dirs on sys.path for intra-module imports
- *(ci)* Run the catalog drift gate against the in-repo skills tree
- *(ci)* Tolerate a host without a skill pack in the catalog gate
- *(discovery)* Surface discover matches + bool flag coercion + catalog rebuild
- *(design)* Correct too-deep depth calculation and support flexible table headers (#37)
- *(cli)* Prefer in-repo skills pack root whenever present (#38)
- *(lint)* Clear all lint-arwaky violations (0 delta) (#39)
- Sort import blocks in root entry and container files (ruff I001)
- Align linter docs/messages with ## Rules removal
- *(ci)* Resolve import sort and test discovery for pr-babysit setup
- *(conftest)* Adjust path traversal for CI environment
- *(conftest)* Add all feature src/ dirs to sys.path
- *(ci)* Resolve dotted feature imports and maintenance/src attribute
- *(test)* Use used_count instead of views/uses in TelemetryRow assertions
- *(ci)* Resolve lint and test failures on PR #61
- *(ci)* Add pytest.ini for non-standard test filenames, use plain pytest in CI
- *(ci)* Show violation details and handle scan errors in lint job
- Remove retired PR-SKILLDESIGN-007 and skip dogfood on empty pack
- *(status)* Sac status carries TelemetryRow + normalise usage.json writers to indent-2 (#62)

### Other

- Reorganize modules into src subpackages with protocol-based wiring

Move each module's agent and capabilities into src/ subpackages with
__init__.py files, and wire agents through capability protocols instead
of concrete implementations. Update the root container, tests, and
benchmarks to the new import paths so each module is a self-contained
package.
- Move traces domain into shared observability package

Consolidate trace-domain contracts, taxonomy requests/responses, and value objects from shared.src.traces into shared.src.observability so the observability layer owns the full trace domain. Re-export the trace symbols from observability/__init__.py and update imports in the CLI and observability modules accordingly; drop the now-empty traces package.

Also fold the "archive" verb into the query-taking lifecycle parser group alongside pin/unpin/lock/unlock/restore/adopt.
- Unify shared kernel across skill domains

- Rename observability `traces` files to `observability_*` and merge the aggregate + protocol contracts into `shared/src/observability` (removes the traces-specific `SkillsRequest`/`SkillsResult`/`SkillsOp` reuse)
- Move module-owned aggregate contracts (`maintenance`, `observability`, `storage`) into `modules/shared/src/<domain>/` so agent orchestrators import through the shared kernel
- Add per-domain AES layers (constant/entity/VO/error/request/response/protocol/utility) for governance, observability, storage, and discovery
- Consolidate `MutationStep`/`MutationPlan`/`MutationOutcome`, shared constants (`ARCHIVE_DIRNAME`, DM markers), and error hierarchy into the common layer; drop the cross-domain design→common re-exports
- Inline the discovery tree-walker helpers and cross-process lock primitives into maintenance utilities to remove the AES201 sibling-utility import
- Scope capability contracts to their owning domain modules

Each domain now defines and exports its own capability protocols instead of
importing them from the shared design contract, removing cross-domain coupling:

- Governance: locker, mover, piner protocols move to the governance contract
- Maintenance: new contract owns prune/purge/archive/restore; protocols
  renamed to Pruner/Purger; adds taxonomy, entity, error, request, response,
  VO, and core utility modules
- Observability: ledger and telemetry protocols move to the observability
  contract alongside the existing traces protocol
- Storage: archiver, backup, restore, and rollback protocols move to the
  storage contract
- Design: contract slimmed to adopter, creator, linter, and runner seams
- Rename design taxonomy modules from skills to design

Rename five taxonomy modules (constant, entity, request, response, vo) to use the design domain prefix, with no content changes.
- Rename design domain contracts and taxonomies to `design_` prefix

- Unify the shared `design` package naming: move `ISkillsAggregate`
  into `contract_design_aggregate.py` and rename
  `contract_skills_protocol.py` to `contract_design_protocol.py`
- Point all imports across the design, governance, maintenance,
  storage, observability, discovery, CLI, and MCP modules at the
  `taxonomy_design_*` and `contract_design_*` modules
- Consolidate `__all__` and layer symbols in the aggregate contract
- Refresh BACKLOG and docstring references to the renamed files
- Pre-cleanup snapshot: modules/shared/src
- *(shared/src)* Remove 7 dead modules + fix 4 trailing newlines
- Consolidate skill naming constants into taxonomy_design_constant

- NAME_MIN, NAME_MAX, and NAME_RE were scattered across the common
  constants module, duplicating their home in the design layer.
- Move their definitions into taxonomy_design_constant.py so it remains
  the single source of truth, and re-point the imports in design's
  __init__.py and taxonomy_design_vo.py accordingly.
- Centralize exit-code constants in shared taxonomy modules

Move EXIT_USAGE and EXIT_ISSUES_FOUND out of the governance and
storage orchestrator agents into their shared constant modules so the
constants are defined once and consumed from shared src. Reorder
maintenance capability imports and surface the MCP adapter through
the package __init__ to remove duplication between barrel and module.
- Add maintenance surface layer re-exports

Create modules/maintenance/__init__.py as the AES surface layer, re-exporting SkillsMaintenanceAgent, SkillsPrune, and SkillsPurge so the package barrel and command modules share one implementation instead of duplicating symbols.
- Move surface_mcp_command.py into src directory

Relocate the module file under src/ to match the standard package layout used by other modules.
- Add maintenance, mcp, observability, and storage skill modules

Add four skill modules to the pack, each with its own backlog, FRD,
benchmarks, agent/capability source, and full test suite:

- maintenance: prune/purge orchestration via ISkillsMaintenanceAggregate
- mcp: MCP adapter exposing sac verbs as tools, wired into root CLI entry
- observability: audit ledger, telemetry, and phrase-scan agents plus root container
- storage: archive/restore/backup/rollback orchestration plus a bootstrap capability

Wire the new agents into the root skills container and root CLI entry, extend
shared contracts with governance entities/errors and maintenance/observability
taxonomy re-exports, and add FR-GOVERNANCE-004 for executing governance
operations through the aggregate contract.
- Add AES root-layer composition root containers across four modules

- Design container: creator, adopter, linter, runner
- Governance container: locker, piner, mover
- Maintenance container: prune, purge
- Storage container: archiver, backup, restore, rollback
- Drop observability traces aggregate contract and its test

Each container wires capabilities into its orchestrator.
Expose the aggregate contract, never the concrete orchestrator.
- Consolidate observability agents into ObservabilityAgent

- Rename SkillsObservabilityAgent to ObservabilityAgent
- Absorb SkillsPhraseScan and the TRACES op into the observability agent
- Drop SkillsPhraseAgent and the separate observability request/response conversion
- Merge TRACES into _OBSERVABILITY_OPS and remove _TRACES_OPS
- Consolidate shared types and utilities into common kernel

Move SkillsRoot and the mutation value objects (MutationStep, MutationPlan,
MutationOutcome) into shared.src.common.taxonomy_common_vo so every domain
imports them from one place instead of design/governance/maintenance
request modules.

Add shared.src.common.taxonomy_common_utility with deduped helpers
(default_pack_root, find_skill_dir, relpath, assert_within_root,
resolve_skill_dir, validate_category_name, set_field) and repoint all
module imports there, removing duplicated copies from discovery,
lifecycle support, skills mutation, and storage utilities.

Merge observability's SkillsObservabilityAgent and SkillsPhraseAgent
into a single ObservabilityAgent behind IObservabilityAggregate, and
update the CLI entry, containers, docs, and tests accordingly.
- Reorganize shared utility imports and hoist deferred imports

- Move iter_skill_mds resolution into the shared storage utility
- Hoist local imports of assert_within_root and atomic_write_json to top level
- Export iter_skill_mds from the common taxonomy utility
- Wire name and citation constants into taxonomy design value objects
- Move iter_skill_mds into shared common taxonomy utility

Relocate iter_skill_mds from modules/shared/src/storage/utility_skill_pack.py to the renamed modules/shared/src/common/utility_common_skills.py (formerly taxonomy_common_utility.py). Update consumers in design, discovery, maintenance prune/purge, and observability to import from the common module, and drop the function and its __all__ entry from utility_skill_pack.
- Move shared skills utilities to utility_common_skills module

- Rename the skills utility module from taxonomy_common_utility to utility_common_skills
- Move iter_skill_mds into the shared skills helpers module
- Hoist shared exit codes and naming constants to taxonomy_common_constant

- Move EXIT_USAGE and EXIT_ISSUES_FOUND from governance and storage
  layer constants into the common layer, eliminating duplication.
- Move NAME_MIN, NAME_MAX, NAME_RE, ARCHIVE_DIRNAME, ASSETS_MARKER_FILENAME,
  and PACK_MARKER_FILENAME from taxonomy_design_constant to common.
- Update imports in orchestrators, design __init__, and design VOs to
  point at the single source of truth.
- Decompose aggregate contracts into per-capability protocol seams

- Governance drops the aggregate execute FR and scopes lock/move/pin to individual locker, mover, and pinner capabilities returning GovernanceResponse
- Maintenance removes archive/restore from its contracts and backlog, keeping only the prune and purger seams, and lifts find_skill_dir to public API in the lifecycle utility
- Storage adds a bootstrap capability FR and splits archive, backup, restore, and rollback into separate per-capability requirements
- Refactor design FRs into capability contracts; drop storage lister/reade

- Rewrite the design FRs as four per-capability contracts (creator, adopter, linter, runner) plus FR-DESIGN-004 for the runner, matching the implemented Skills* capabilities.
- Remove ISkillsListerProtocol and ISkillsReaderProtocol from the storage contract layer; those read/list seams are no longer storage-domain contracts.
- Document AES rule details and generalize AES706 to PR ID folder mapping

- Add severity, trigger, fix, and scope tables for AES301–AES305
- Document AES303 missing/empty definition sub-checks and AES304 forbidden bypass patterns
- Rename AES706 to PR ID Folder Mapping and generalize violation ids beyond PR-LA
- Remove outdated cross-module composition paragraph from AES702
- Discovery review issues (#5)

* Fix discovery input validation, ambiguous matches, and catalog fallback

- Treat empty or whitespace-only discover queries as errors (exit 2) and allow a skill literally named "None"
- Return exit 2 with an "Invalid limit" message for non-numeric discover limits instead of raising
- Resolve a single exact/prefix match; return None when matches are ambiguous so readers never pick the wrong skill
- Name the actually walked root in list_skills_json output
- Delete root_discovery_container and import ISkillsDiscoveryAggregate from the shared discovery package
- Add unit, integration, and e2e tests covering validation, fallback, and match resolution

* Modularize root_skills_container with discovery root container

Add modules/discovery/src/root_discovery_container.py (DiscoveryContainer +
create_discovery_feature) following the established AES root-layer container
pattern used by design, governance, maintenance, observability, and storage.
Refactor modules/root_skills_container.py to delegate discovery wiring to
create_discovery_feature() instead of importing and instantiating the four
discovery capabilities directly.

Also restore modules/discovery/src/__init__.py (package marker, deleted as
dead code in the prior discovery review round) so discovery.src is a proper
package, and add modules/discovery/tests/DEFECTS.md logging the six fixed
discovery defects.
- Discovery review issues (#6)

* Fix discovery input validation, ambiguous matches, and catalog fallback

- Treat empty or whitespace-only discover queries as errors (exit 2) and allow a skill literally named "None"
- Return exit 2 with an "Invalid limit" message for non-numeric discover limits instead of raising
- Resolve a single exact/prefix match; return None when matches are ambiguous so readers never pick the wrong skill
- Name the actually walked root in list_skills_json output
- Delete root_discovery_container and import ISkillsDiscoveryAggregate from the shared discovery package
- Add unit, integration, and e2e tests covering validation, fallback, and match resolution

* Modularize root_skills_container with discovery root container

Add modules/discovery/src/root_discovery_container.py (DiscoveryContainer +
create_discovery_feature) following the established AES root-layer container
pattern used by design, governance, maintenance, observability, and storage.
Refactor modules/root_skills_container.py to delegate discovery wiring to
create_discovery_feature() instead of importing and instantiating the four
discovery capabilities directly.

Also restore modules/discovery/src/__init__.py (package marker, deleted as
dead code in the prior discovery review round) so discovery.src is a proper
package, and add modules/discovery/tests/DEFECTS.md logging the six fixed
discovery defects.

* Delegate all feature wiring to root containers in root_skills_container

Replace direct agent/capability imports and inline construction in
modules/root_skills_container.py with calls to each feature's root
container factory:

- create_design_feature (design)
- create_discovery_feature (discovery)
- create_governance_feature (governance)
- create_maintenance_feature (maintenance)
- create_observability_feature (observability)
- create_storage_feature (storage)

Each root container owns its capability wiring (AES root-layer contract).
root_skills_container.py now only orchestrates the six feature aggregates
and maps SkillsOp to the correct agent, without importing concrete
capability classes for any feature.
- Rakaarwaky/implement skill modules review fixes (#7)

* Fix review findings: path traversal, error handling, and dead code in sk

- Add `assert_within_root` checks in `SkillsCreator.create_skill()` to prevent path traversal via `../` in category or skill names
- Catch `ValueError` in `_mutate_skill()` so capability failures return controlled `SkillsResult` instead of unhandled tracebacks
- Derive lint exit code from filtered `issue_count` instead of `unfiltered_issue_count`
- Remove type-contract violation: stop assigning `report.get("applied", ())` dicts to `SkillsResult.records`
- Add `phrases_exact`/`phrases_stems`/`phrases_lines` fields to `SkillsResult` so `sac phrases` no longer crashes
- Include `dry_run` in the prune report so the renderer can detect dry-run without string-matching on the message
- Remove `ignore_errors=True` from `shutil.rmtree` in purge so `OSError` propagates instead of being silently swallowed
- Fix governance protocol/impl return type mismatch (`GovernanceResponse` → `dict`)
- Remove duplicate `ISkillsStorageAggregate` from `contract_storage_protocol.py`
- Replace hard-coded `parents[N]` path resolution with marker-based `find_repo_root()`
- Remove dead `SkillsFacade` class and unused `ISkillsStorageAggregate` import from root container
- Replace MCP `str(result)` fallback with a meaningful `"{op}: exit {exit_code}"` string
- Remove no-op `--compact` ledger flag and dead `SkillsMcpAdapter` wiring from root entry
- Add DEFECTS.md logs and regression tests for all fixed defects

* Simplify skill modules: thread dry_run, drop wrappers and no-op flag

- Thread dry_run through SkillsResult/MaintenanceResponse instead of recovering it with ast.literal_eval/string matching in prune rendering.
- Remove redundant default_pack_root wrapper; discovery modules import it from common.utility_common_skills directly.
- Drop the speculative parents[7] fallback in find_repo_root; raise SkillsUsageError when no repo marker exists.
- Replace import-time sys.path side effect plus discard in root_cli_entry with an explicit bootstrap_ns_roots() call.
- Remove the no-op --compact ledger flag from CLI, usage banner, and MCP.

* Apply code review fixes: import order and table formatting

- Reorder imports in discovery reader and root skills container per import grouping conventions
- Move SkillsMcpAdapter import to the top of the observability unit test
- Wrap long Done entries in governance BACKLOG.md table cells
- Fix markdown table separator rows in mcp DESIGN.md and shared DATA.md
- Add Architecture reference row to governance BACKLOG.md

* Apply skill module review fixes across docs and code

- Wrap long lines in Markdown tables to satisfy lint width rules
- Normalize import grouping and line lengths in agent, capability, root, and shared source files
- Return typed LockState/PinState instead of ad-hoc dicts from locker/piner capabilities
- Re-export the T TypeVar from the discovery request taxonomy so orchestrators can import it
- Inline find_repo_root in the path bootstrap utility to drop a cross-package import
- Import the MCP adapter in the root CLI entry to satisfy surface reachability
- Reorder test and bench imports to keep module-level symbols grouped and sorted

* fix(frd): align Functional Requirements with template and add BACKLOG links

Align all four feature FRD files (storage, governance, maintenance,
observability) with the FRD template line-by-line:
- Bold cell headers in Technical Specification tables (**Input**, **Output**, **Protocol**, **Method**, **Event**, **Error**)
- Use canonical Test table columns (Context | When Action | Then Observable Result)
- Remove blank lines after section headers
- Add BACKLOG.md link to each Reference section

Resolves AES609:line_drift and AES609:no_backlog_link violations.

* fix(frd): add blank lines around lists in storage FRD

Add blank lines after section headings and around list items in
modules/storage/FRD.md to satisfy markdownlint MD022/MD032/MD058
while keeping the FRD template structure intact.

* Add create_mcp_adapter factory, drop unused skills piner imports

- Expose SkillsMcpAdapter construction at the root entry layer as the AES506 reachability seam instead of a side-effect import.
- Remove PIN_STATE_PINNED/PIN_STATE_UNPINNED imports superseded by PinState in capabilities_skills_piner.
- Remove blank lines between local and shared imports in root containers
- Rename skill-design to Skill Authoring across docs

Rename the pack from "skill-design" to "Skill Authoring" in AGENTS.md,
CONTRIBUTING.md, PRD.md, README.md, and ROADMAP.md so documentation
matches the Skill Authoring skill pack name.

Delete the resolved review-04913700-simplicity.md review note.
- Expand README command reference to cover all sac subcommands

- Replace abbreviated quick-start table with full per-section command
  tables (discovery, observation, mutations, create, lifecycle,
  archive/restore, backup/rollback)
- Document dry-run-by-default convention (omit --apply to preview)
- Update exit-code summary and usage banner note
- Add stdio MCP server exposing sac skill commands as MCP tools

- New modules/mcp/src/surface_mcp_stdio_server.py wraps SkillsMcpAdapter over MCP stdio so any MCP client (e.g. Grok Build) can call sac list/read/lint/catalog/discover/move/archive/create and lifecycle verbs through a single stdio entry point.
- Consolidate shared-kernel imports: move MutationOutcome/MutationPlan/MutationStep into common taxonomy VO and move assert_within_root/validate_category_name/resolve_skill_dir/set_field into common utility_common_skills so design/storage/observability modules import from the common layer instead of sibling domain utilities.
- Point observability phrase scan at the consolidated observability contract and taxonomy modules.
- Update mcp package import path to surface_mcp_command under src/.
- Move install.sh from skill-authoring/scripts to tools/scripts

Relocates the sac CLI installer into the tools tree so it ships with the
submodule. Updates the repo-root path walk (SCRIPT_DIR/.. now resolves to
tools/) and the self-referencing usage comments.
- Remove backup, bootstrap, rollback capabilities (#16)
- Move skill archive target to ~/.agents/skills/.archive/ (#19)

- Replace `_archive/` with home-based `~/.agents/skills/.archive/` for archive and restore operations.
- Add ARCHIVE_DIRNAME and ARCHIVE_REL_PATH storage constants; wire ARCHIVE/RESTORE verbs and SkillsArchiver.archive into the shared protocol.
- Propagate SkillsError exit codes and add unit, contract, and integration coverage for archive/restore round-trips.
- Remove the adopt verb and adopter capability end to end (#20)
- Remove surface MCP stdio server entrypoint

Delete `surface_mcp_stdio_server.py`, removing the stdio MCP transport
wrapper that exposed `sac` skill commands as MCP tools.
- Fix markdown formatting in FRD.md

Normalize fenced code block, tables, and list indentation across
FRD.md; restore missing capability/contract terms dropped from
FR-DESIGN-001 and FR-DESIGN-002 headings.
- Update design BACKLOG to drop lifecycle cross-reference

Remove lifecycle verb cross-reference from design BACKLOG
- Align design backlog tables with updated column widths
- Fix malformed markdown tables in FRD.md
- Fix sac catalog --read to return catalog.json content (#31)

The CLI catalog --read path failed because the discovery orchestrator
ignored the build/read flags and only rebuilt the catalog, leaving the
catalog_text field empty. The surface then reported "not found".

Wire the tri-state build/read flags through _execute_catalog:
build-only rebuilds and skips the read; read-only returns the tracked
bytes; default (no flags) rebuilds and reads in one pass. A missing
artifact on read-only returns exit 1 with the read message.

Adds catalog_text to DiscoveryResponse and maps it through the root
container converter so the surface renders the JSON. Adds four unit
tests covering the read/build/both/missing-artifact flag combinations.
- Add `sac memory` subcommand to mine memory-v2 topics and observations

- Add `sac memory` CLI routing in surface_skills_command.py with `--grok-home`,
  `--run-dir`, `--days`, `--since-last`, and `--json` flags
- Add `scan_memory()` to SkillsPhraseScan: read memory-v2 topics and
  observations, classify them into learn/stale/unlearn/keep sections, build
  a deterministic MemoryReport, and persist `memory.json` into the run dir
- Add MemoryReport, MemoryTopicRow, and MemoryObservationRow dataclasses in
  the observability VO layer, and carry the report through SkillsResult
- Route the new `traces_action=memory` in the observability orchestrator
- Add unit and integration tests covering the new report payload and the
  memory.json artifact
- Record_view only fires on READ, not RUN/LINT (#34)
- Fix category filter, depth walker, and resilient SKILL.md reads (#35)

- Keep library-wide issues (duplicate name/description) visible in every
  category-filtered report since they carry neither category nor path.
- Walk the full subtree at min-depth 3 so SKILL.md files at depth 4+ are
  flagged TOO_DEEP instead of silently escaping the rule.
- Tolerate corrupt SKILL.md files by decoding with errors="replace" and
  skipping the reference check on OSError, so one bad file cannot abort the
  whole scan.
- Add min_depth mode to the depth walker and reject conflicting args.
- Rakaarwaky/export index section (#40)

* Add Index section and file-type filter to skills exporter

- Exported Markdown now leads with a generated Index listing every
  exported file, giving readers a quick table of contents.
- Filter collected files to supported text extensions (.md, .py, .rs,
  .ts, .json, .sh) so binary/cache noise is skipped.
- Add UT-STORAGE-005 covering Index ordering and extension filtering.

* feat(storage): add Index section to skills exporter output
- Enforce exact table headers in skills linter

Require SKILL.md rules and routing tables to match exact header
specifications (| ID | Rule | Check | and | Scenario | File | Purpose |),
update related issue messages, and replace hardcoded user paths in
observability tests.
- Remove ledger capability (SkillsLedger) across all layers (#44)

- Delete modules/observability/src/capabilities_skills_ledger.py
- Remove ISkillsLedgerProtocol from contract_observability_protocol.py
- Remove ledger import/wiring from contract_observability_aggregate.py
- Remove _execute_ledger from agent_observability_orchestrator.py
- Remove SkillsLedger from root_observability_container.py
- Remove LEDGER from SkillsOp enum in taxonomy_design_request.py
- Remove EntryId, LedgerEntry VOs
- Remove ledger-only constants/helpers from utility_lifecycle_support.py
- Remove sac ledger CLI verb and sac_ledger MCP tool
- Remove SkillsOp.LEDGER from root_skills_container.py
- Remove ledger tests from integration_observability.py, unit_mcp_schema.py
- Update README, FRD, BACKLOG, DESIGN, PRD docs (FR-observability-001 removed)
- Zero references to 'ledger' remain in the codebase
- Execute Plan: 41bb001c — Split sac phrases into sac phrases + sac usage (#47)

* chore(observability): split sac phrases into sac phrases + sac usage, consolidate trace artifacts

- Add _cmd_usage() parallel to _cmd_phrases() with traces_action 'usage',
  run_dir default ~/.agents/skills
- Add _execute_usage_traces(): calls scan.scan_sessions() only, folds into .usage.json
- Change _cmd_phrases/_cmd_memory run_dir default from ~/.agents/learn to ~/.agents/skills
- Scope _clear_run_dir per-action (phrases/usage/memory)
- Extend .usage.json sidecar schema with sessions/last_used/via
- Analytics fields refresh even when used_count is unchanged
- Remove 'usage' from _LIFECYCLE_OPS (routed via TRACES op)
- Add sac usage to CLI usage banner and README observation table

* fix(pr-1): resolve review issues 12-17 and add missing tests

- Remove dead _render_usage and lifecycle usage branch (Issues 12, 15)
- Remove shadowed lifecycle sac usage from _LIFECYCLE_OPS routing and _print_usage (Issue 15)
- Drop unused namespace assignments and add --json flag to phrases/usage/memory parsers (Issues 14, 17)
- Gate _write_usage on action == 'usage' in scan_sessions (Issue 13)
- Initialize records list outside isdir guard to prevent UnboundLocalError on empty sessions root (Issue 10)
- Update README.md 30-day window docs and remove lifecycle sac usage row (Issue 16)
- Add unit tests for _clear_run_dir per-action scoping, _fold_used_count_into_sidecar analytics seeding, and standalone sac usage scan (Issues 3, 4, 6)

* fix(pr-1): remove phantom --json flag, add usage OK status, fix stale docs/tests

- Remove --json flag from sac phrases/usage/memory parsers (renderers emit JSON unconditionally)
- Remove [--json] from help text in _print_usage() and README.md
- Add [OK] status line to _render_usage_scan reporting sessions scanned and skills folded into .usage.json
- Pad Observation help block columns for alignment
- Update stale ~/.agents/learn docstrings to ~/.agents/skills
- Fix phrases mined message from phrase.json to phrases.json
- Add memory.json survival assertions to UT-OBS-005/006
- Add UT-OBS-010/011 for _baseline_record() defaults and _normalize() preservation
- Commit previously uncommitted lint fixes from prior reviewer

* fix: remove stdout-polluting [OK] line from sac usage; module-level import json; guard _clear_run_dir unknown action

- Remove redundant [OK] status line from _render_usage_scan so sac usage
  emits clean JSON (fixes sac usage | jq). The JSON payload already carries
  sessions_seen and session_records.
- Replace three inline "import json as _json" with single module-level
  "import json" in surface_skills_command.py.
- Use .get(action, ()) instead of }[action] in _clear_run_dir to avoid
  unhandled KeyError on unknown actions.
- Observability Traces Capability Split: Dedicated Module per JSON Artifact (#48)

* feat(observability): add shared clear_run_dir utility (PR 1)

Extract per-action run-dir clearing into stateless shared utility
shared/src/observability/utility_observability_run_dir.py:
clear_run_dir(run_dir, action=phrases) clears phrases.json /
usage.json / memory.json only (never sessions/ or manifest.json,
which scan_sessions owns).

Wire clear_run_dir into root_observability_container.py so AES504
(utility orphan) passes on PR 1's tree. No new constructor params
yet; no capability consumes it until PRs 2-3.

capabilities_skills_phrase_scan.py unchanged — PR 4 migrates its
_clear_run_dir to this utility.

* fix(observability): harden clear_run_dir against None dir, permission errors, unknown actions

- Guard None/falsy run_dir as a no-op instead of TypeError from os.path.abspath
- Wrap rmtree/remove in try/except OSError; surface a human-friendly
  actionable message instead of a raw traceback
- Raise ValueError for unknown actions instead of silently no-opping
- Align docstring with code: targets phrases.json (plural) now; PR-5
  rename tracked separately

* feat(observability): add SkillsObservabilityMemory capability (PR 2)

- New capabilities_observability_memory.py implementing ISkillsMemoryProtocol
  with scan_memory(grok_home, run_dir) that reads memory-v2 topics/observations
  and writes memory.json into run_dir; uses shared clear_run_dir utility.
- New ISkillsMemoryProtocol in contract_observability_protocol.py (one abstract
  method: scan_memory).
- Wire SkillsObservabilityMemory into ObservabilityContainer via backward-
  compatible memory constructor param (default-constructed). Makes AES503
  (capabilities orphan) pass on PR 2's tree before the agent consumes it in
  PR 4.
- Moved from capabilities_skills_phrase_scan.py; PR 4 removes scan_memory from
  that file.

* feat(observability): add phrase and usage capabilities (PR 3)

Add capabilities_observability_phrase.py (SkillsObservabilityPhrase.build_phrases
writes phrase.json, singular per FRD) and capabilities_observability_usage.py
(SkillsObservabilityUsage.write_usage writes usage.json). Both use the shared
clear_run_dir utility and are self-contained (no cross-capability imports).

Wire both into root_observability_container via backward-compatible phrase/usage
constructor params (default-constructed). Add ISkillsPhraseProtocol and
ISkillsUsageProtocol to the observability contract file. Add phrase/usage
params to ObservabilityAgent.__init__ so the container can inject them; agent
dispatch is rewired in PR 4.

Do not modify capabilities_skills_phrase_scan.py (PR 4 handles the trim).

* fix(observability): resolve review defects in capabilities_observability_memory.py

- Remove unused clear_run_dir import and __all__ entry (AES203)
- Remove dead SIGNAL_SECTION_RE constant
- Remove dead 'if cutoff is None' branch in keep_ok
- Rename grok_home/run_dir locals to grok_home_path/run_dir_path
  to stop shadowing NewType parameters (mypy)

* fix(observability): align phrase.json clearing with write artifact

- Add "phrase" action to shared clear_run_dir targets map clearing phrase.json
- Call clear_run_dir(action="phrase") in build_phrases so re-runs clear the same phrase.json artifact they write (fixes stale phrase.json on re-run)
- Fix comment/docstring to match actual phrase.json clearing behavior
- Remove unused class attributes USER_QUERY_RE, DEFAULT_DROP_PATTERNS, TURN_CAP
- Drop unused key_name param from SkillsObservabilityPhrase._top and callers
- Reword write_usage docstring: sidecar fold delegated to telemetry in PR 4

* chore(observability): move sidecar fold to telemetry; add per-capability protocols; rewire agent + container; trim phrase-scan module

- Add fold_used_count_into_sidecar to ISkillsTelemetryProtocol and SkillsTelemetry
  using read_telemetry / load_usage_sidecar from new utility_observability_usage
  (satisfies AES504 utility orphan).
- Remove build_phrases from ISkillsTracesProtocol; ISkillsPhraseProtocol owns it.
- Trim capabilities_skills_phrase_scan.py to scan_sessions + stateless helpers;
  remove build_phrases, _top, _normalize, _write_phrases, _write_usage,
  _fold_used_count_into_sidecar, scan_memory, _split_frontmatter and their imports.
- Rewire ObservabilityAgent: add memory constructor param; _execute_phrases uses
  self._phrase.build_phrases; _execute_usage_traces uses self._usage.write_usage
  then self._telemetry.fold_used_count_into_sidecar (no direct sidecar write);
  _execute_memory uses self._memory.scan_memory.
- Pass memory through ObservabilityContainer to the agent.
- Update tests to reflect new seam boundaries.

* fix: PR 4 review defects — sidecar path, read_telemetry filter, dead code, mypy

- fold_used_count_into_sidecar writes via pack_usage_path() to ~/.agents/skills/.usage.json
- read_telemetry filters non-dict sidecar values; load_usage_sidecar reads usage.json directly
- remove dead self._memory field from ObservabilityContainer
- remove dead action parameter from scan_sessions / ISkillsTracesProtocol
- remove dead request.flags["run_dir"] = run_dir assignments; wrap SkillsRootError in ErrorMessage

* PR 5: Update observability tests for new modules capability wiring

Rewrite IT-OBS-001 to test full agent flow (scan_sessions → write_usage → fold_used_count_into_sidecar) writing usage.json. Update _clear_run_dir unit tests to target shared utility clear_run_dir with action scoping (usage clears usage.json preserving phrase.json, phrase clears phrase.json preserving usage.json, memory clears memory.json only). Add unit tests asserting each new capability writes its own JSON artifact (build_phrases → phrase.json, write_usage → usage.json, scan_memory → memory.json). Add integration tests for agent-to-new-capability routing (_execute_phrases → build_phrases, _execute_usage_traces → write_usage + fold_used_count_into_sidecar, _execute_memory → scan_memory). Update phrases.json → phrase.json references throughout.

* fix: make observability tests hermetic and fix phrase.json naming

- Monkeypatch pack_usage_path to tmp_path in UT-OBS-008, IT-OBS-001, IT-OBS-002 so tests no longer pollute the real host ~/.agents/skills/.usage.json sidecar
- Replace /home/raka/.grok with tmp_path-based grok_home in integration tests for hermetic, deterministic runs
- Remove unused  assignment (ruff F841) in test_build_phrases_writes_phrase_json
- Fix agent message to say phrase.json (singular) instead of phrases.json (plural)
- Fix clear_run_dir 'phrases' action to clear phrase.json instead of stale phrases.json
- Remove skills runner capability and lifecycle ops (#54)

- Drop the skills-runner capability and its `RUN`/`PAUSE`/`RESUME` verbs
  across CLI surface, MCP tools, orchestrator, container, and shared contracts
- Remove the related enum values (`SkillsOp.RUN`/`PAUSE`/`RESUME`,
  `MaintenanceVerb.RUN`/`PAUSE`/`RESUME`) and the `ISkillsRunnerProtocol`
  seam
- Update README and design/maintenance docs to reflect that automatic
  lifecycle transitions and pause/resume are no longer available
- Support auditing a skill pack at PATH in sac lint

Update CLI help text to document linting all skills or auditing a pack at PATH. Wire up SkillsOp.LINT in the MCP surface adapter and add _render_lint_report to emit lint results as plain text, 1:1 with the CLI output without ANSI codes.
- Drop Rules heading and table from SKILL.md linter

Remove the required `## Rules` H2 heading and `| ID | Rule | Check |`
table from skill shape validation. `## Routing` is now the only allowed
H2 heading, and the missing-rules-heading and rules-table-missing issue
types are dropped along with their messages and test coverage.
- Enforce routing-table header '| Scenario | File | When To Read |' in the linter

Rename the routing-table header from 'Purpose' to 'When To Read' across the
linter, rule SSOT, issue message, and test fixture, so the 14-rule linter
now enforces the new header format. Add a negative test asserting the legacy
'Purpose' header is rejected with ROUTING_TABLE_MISSING.

- modules/design/src/capabilities_skills_linter.py: header cell match
- modules/shared/src/design/taxonomy_design_constant.py: rule doc
- modules/shared/src/design/taxonomy_design_vo.py: issue message
- modules/design/tests/unit_design.py: fixture + negative test
- Let me look at the staged changes more carefully to understand the primary change

Based on the staged diff, the primary change is removing all body-shape validation rules from the linter (14 rules down to 7), keeping only frontmatter checks. The argument-hint check is moved into the per-skill frontmatter loop, and body-shape rules (headings, routing table, intro paragraph, deep headings) are removed from the linter, shared constants, taxonomy enums, and PRD/ROADMAP docs.

Here's the commit message:

```
Remove body-shape rules from linter; keep frontmatter checks only

- Drop 7 body-shape rules (H1/H2 heading, routing table, intro
  paragraph, deep headings) from the validator, shared constants,
  and IssueType enum; linter now runs 7 frontmatter rules instead of
  14
- Move argument-hint check into the per-skill frontmatter loop so it
  runs alongside when-to-use and description checks
- Update PRD and ROADMAP to reflect that --create and --improve no
  longer enforce body shape
- Replace body-shape unit tests with a frontmatter-only test that
  confirms any body content passes when frontmatter is valid
```
- Fix typo in capabilities module name and tidy import ordering

- Rename `capabilties_skills_usage.py` to `capabilities_skills_usage.py` and update the container, tests, and FRD references so the misspelled filename no longer leaks into docs and import paths.
- Remove stray blank lines and reorder imports so module-level imports stay contiguous.
- Register observability contract, taxonomy, and utility files as AES501/502/504 lint exceptions to stop the arch scan flagging cross-domain seam files.
- Collapse observability domain to usage-only contract

Drop traces, phrases, and memory seams, the aggregate entry point, and the
domain's error/request/response modules; the usage capability now also
implements the traces scan directly, so no capability contract is needed
for that path.

- shared observability exports keep only the usage protocol and existing VO/entity symbols
- `SkillsObservabilityUsage` re-exported as `ISkillsUsageProtocol` and noted as covering `scan_sessions`
- cli backlog: point FRD at `none` instead of the design draft
# Changelog
