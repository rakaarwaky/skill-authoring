---
trigger: always
description: "AGENTS.md operational guide for Skill Authoring pack."
---

# AGENTS — Skill Authoring

## Agent Overview

Skill Authoring is the skill-authoring skill that keeps the skill tree clean, correct, and consolidated. It runs one of three modes per invocation: `--create` builds a publishable `SKILL.md` plus its `references/` from a described job, `--improve` audits an existing skill against the shared lint standard and applies the repair edit recipe, and `--prune` collapses duplicate or same-purpose skills into one folder and archives the dropped duplicates. Agents generating code, docs, or suggestions must only edit files under this repo's `modules/` and `skills/` trees and must keep every flag and mode term in lockstep across `SKILL.md` and its reference files.

## Runtime

| Aspect          | Detail                                          |
|-----------------|-------------------------------------------------|
| Language        | Python                                          |
| Environment     | `uv` (Python package manager)                   |
| Artifacts       | `SKILL.md`, `references/`, `scripts/`           |
| Package Manager | uv                                              |
| Version Probe   | `uv --version`                                  |
| Setup           | `uv sync`                                       |
| Activation      | `source .venv/bin/activate`                     |

## Project Structure

```text
.
├── PRD.md                      # What the tool does and why
├── ROADMAP.md                  # What ships next, in order
├── README.md                   # How to use / every command
├── AGENTS.md                   # This file — how to work here safely
├── CONTRIBUTING.md             # Branch, commit, and PR conventions
├── ARCHITECTURE.md             # Layer contract and linter rule catalog
├── DESIGN.md                   # Design notes (DESIGN-NNN) + decision log
├── SKILL.md                    # Skill frontmatter + routing table
├── lint_arwaky.config.yaml     # Lint gate configuration
├── scripts/                    # Non-trivial logic referenced by SKILL.md (install.sh)
└── modules/                    # Vertical-sliced AES layer implementation
    ├── cli/                    # surface (sac verbs) + utility logging
    ├── design/                 # authoring agent + linter capabilities + FRD/BACKLOG
    ├── discovery/              # catalog + read + discover capabilities + FRD/BACKLOG
    ├── maintenance/            # prune / pin / usage capabilities + FRD/BACKLOG
    ├── mcp/                    # MCP stdio surface (15 tools) + DESIGN/BACKLOG
    ├── storage/                # archive / restore / export agent + FRD/BACKLOG
    ├── shared/                 # contract + taxonomy + utility kernel + DATA/BACKLOG
    ├── root_skills_container.py  # composition root (wiring)
    ├── root_cli_entry.py         # CLI entry (sac dispatch)
    └── root_mcp_entry.py         # MCP entry (stdio)
```

Each `modules/<name>/` folder carries its own `DESIGN.md`, `FRD.md` (or `DATA.md` for shared), and `BACKLOG.md` describing that slice; the module BACKLOGs are the per-slice backlog of record, and their dated "Backlog Status" sections are where implementation state and evidence live.

## Commands

| Category     | Command                              | Scope      | CI Gate                |
|--------------|--------------------------------------|------------|------------------------|
| Test (all)   | `uv run pytest modules/ -q` | All | ci.yml: Module tests |
| Test (unit)  | `uv run pytest modules/ -q -m "not dogfood"` | One unit | ci.yml: Skills and shared tests |
| Test (file)  | `uv run pytest <path-to-test-file> -q` | One file | ci.yml: Module tests |
| Lint         | `sac lint`                           | All        | ci.yml: Skill pack lint |
| Type Check   | `uv run mypy modules/` | All | ci.yml: Python compile check |
| Arch Scan    | `lint-arwaky-cli scan .`             | All        | ci.yml: Architecture scan |

The module test suites live under `modules/{design,discovery,maintenance,mcp,storage}/tests/`, each with `unit/`, `contract/`, `integration/`, `acceptance/`, `dogfood/`, `smoke/`, and `e2e/` prefixes. The CLI surface itself has no dedicated test folder — it is exercised through the aggregate and surface seams.

## Reference

| Artifact       | Purpose                                    | Link |
|----------------|--------------------------------------------|------|
| README         | What the tool does, every command, install | [README.md](README.md) |
| CONTRIBUTING   | Branch, commit, and PR conventions         | [CONTRIBUTING.md](CONTRIBUTING.md) |
| PRD            | What the product does and why               | [PRD.md](PRD.md) |
| ROADMAP        | What ships next, in order                  | [ROADMAP.md](ROADMAP.md) |
| ARCHITECTURE   | Layer contract for every module            | [ARCHITECTURE.md](ARCHITECTURE.md) |
| DESIGN         | Design notes and decision log              | [DESIGN.md](DESIGN.md) |
