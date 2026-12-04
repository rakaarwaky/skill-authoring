# CONTRIBUTING — Skill Authoring

## Contribution Overview

Fork the repo, branch from `main`, implement against the FRD spec, write tests, self-review against the PRD acceptance criteria, then submit a PR linked to the BACKLOG ID. A change is ready to merge when it passes the Test, Lint, Type Check, and Arch Scan CI gates.

## Contribution Guidelines

Commands are verbatim and copy-pasteable. Steps are numbered and sequential; prerequisites come before dependents. Paths are relative to the repo root. No secrets or credentials appear in any configuration shown. Templates carry comments that explain what to fill and why.

## Workflow

| Step | Action | Detail |
|------|--------|--------|
| 1 | Fork / Branch | Branch from `main` using `git checkout -b feat/<short-name>` |
| 2 | Implement | Follow the module FRD/DESIGN spec, write tests in the module's `tests/` folder |
| 3 | Self-review | Check against the PRD acceptance criteria and the module BACKLOG closing conditions |
| 4 | Submit PR | Link to the BACKLOG ID (or module DESIGN note), describe what changed and why |
| 5 | Review | Maintainer approval after CI passes |
| 6 | Merge | Squash merge into `main` via the Mergify queue |

## Commit Convention

Conventional commits. The scope is the touched module (`design`, `discovery`, `maintenance`, `mcp`, `storage`, `cli`, `shared`), not the legacy `skill-design` package name.

| Type | Usage | Example |
|------|-------|---------|
| `feat` | New feature | `feat(mcp): add sac_status MCP tool` |
| `fix` | Bug fix | `fix(design): correct frontmatter key validation` |
| `docs` | Documentation only | `docs(frd): update FR-DESIGN-001` |
| `test` | Adding/updating tests | `test(discovery): add edge case for empty catalog` |
| `refactor` | Code refactor, no behaviour change | `refactor(storage): extract archive plan builder` |
| `chore` | Maintenance, deps, config | `chore: bump dependencies` |

## Reference

| Artifact | Purpose | Link |
|----------|---------|------|
| PRD | Business goals, user stories, and scope | [PRD.md](PRD.md) |
| Architecture | Layer contract and linter rule catalog | [ARCHITECTURE.md](ARCHITECTURE.md) |
| ROADMAP | What ships next, in order | [ROADMAP.md](ROADMAP.md) |
| AGENTS | Repo map, commands, and how to work here | [AGENTS.md](AGENTS.md) |
