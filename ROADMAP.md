# ROADMAP — Skill Authoring

## Progress Overview

The Skill Authoring pack ships six feature modules — cli, design, discovery, maintenance, mcp, and storage — each wired through the shared AES layer tree under `modules/`. The design module owns `create` and `lint` verbs; discovery owns `list`, `read`, `catalog`, and `discover`; maintenance owns `prune`, `pin`, `unpin`, `move`, `usage`, and `status`; storage owns `archive`, `restore`, and `export`. The cli surface routes all 21 `sac` verbs (including `list-unmanaged` and `list-archived`) to the composed aggregate. The mcp surface exposes 15 MCP tools with 1:1 CLI equivalence. The `sac lint` gate (16-rule validator) is the mechanical check every mode runs before declaring done.

## Roadmap Status

### PR-SKILLDESIGN-001: cli

| Aspect | Detail |
|--------|--------|
| Priority | P0 |
| State | Done |
| Dependencies | None |
| Updated | 2026-12-05 |
| Backlog | [BACKLOG.md](modules/cli/BACKLOG.md) |

### PR-SKILLDESIGN-002: design

| Aspect | Detail |
|--------|--------|
| Priority | P1 |
| State | Done |
| Dependencies | None |
| Updated | 2026-12-05 |
| Backlog | [BACKLOG.md](modules/design/BACKLOG.md) |

### PR-SKILLDESIGN-003: discovery

| Aspect | Detail |
|--------|--------|
| Priority | P2 |
| State | Done |
| Dependencies | None |
| Updated | 2026-12-05 |
| Backlog | [BACKLOG.md](modules/discovery/BACKLOG.md) |

### PR-SKILLDESIGN-004: maintenance

| Aspect | Detail |
|--------|--------|
| Priority | P2 |
| State | Done |
| Dependencies | None |
| Updated | 2026-12-05 |
| Backlog | [BACKLOG.md](modules/maintenance/BACKLOG.md) |

### PR-SKILLDESIGN-005: mcp

| Aspect | Detail |
|--------|--------|
| Priority | P2 |
| State | Done |
| Dependencies | None |
| Updated | 2026-12-05 |
| Backlog | [BACKLOG.md](modules/mcp/BACKLOG.md) |

### PR-SKILLDESIGN-006: storage

| Aspect | Detail |
|--------|--------|
| Priority | P2 |
| State | Done |
| Dependencies | None |
| Updated | 2026-12-05 |
| Backlog | [BACKLOG.md](modules/storage/BACKLOG.md) |

> **As of 2026-12-05** — All six PR items are in Done state; each module is wired through `modules/root_skills_container.py`. The runner capability (FR-maintenance-002) was removed 2026-11-27 (no `run`/`pause`/`resume`). The observability domain was collapsed to usage-only in commit `b554ceb` (2026-12-02); phrases and memory mining are out of scope. `sac lint` runs the 16-rule validator; the mcp surface exposes 15 MCP tools. Open work: extend the 16-rule validator catalog to new frontmatter edge cases as discovered.

## Reference

| Artifact | Purpose | Link |
|----------|---------|------|
| PRD | Business goals, user stories, and scope | [PRD.md](PRD.md) |
| Architecture | System boundaries, tech stack, and infra | [ARCHITECTURE.md](ARCHITECTURE.md) |
