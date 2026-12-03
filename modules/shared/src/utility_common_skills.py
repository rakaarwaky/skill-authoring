"""Cross-feature utility functions (AES common layer).

Pure helpers consumed by more than one module domain
(discovery, design, storage, maintenance, governance, observability).
A module must import these from here rather than reaching into a sibling
domain's utility module — this is the anti-coupling seam.

Everything here is pure data / helpers with no imports from capability,
agent, root, or surface layers.
"""

from __future__ import annotations

import os
from pathlib import Path

try:
    import fcntl as _fcntl
except ImportError:  # pragma: no cover - POSIX only
    _fcntl = None

from shared.src.taxonomy_common_constant import (
    ARCHIVE_DIRNAME,
    IGNORED_CATEGORY_DIRS,
    NAME_MAX,
    NAME_MIN,
    NAME_RE,
)
from shared.src.taxonomy_common_error import (
    CategoryNameError,
    SkillNotFoundError,
    SkillsUsageError,
)
from shared.src.taxonomy_common_vo import SkillsRoot

__all__ = [
    "assert_within_root",
    "default_pack_root",
    "find_repo_root",
    "find_skill_dir",
    "iter_skill_mds",
    "relpath",
    "resolve_lint_root",
    "resolve_skill_dir",
    "set_field",
    "validate_category_name",
]


# Repo markers recognized by ``find_repo_root``.
_REPO_MARKERS = (".git", "pyproject.toml")


def find_repo_root(start: Path | None = None) -> Path:
    """Walk up from *start* (default: this file's directory) until a repo marker is found.

    The first ancestor directory containing ``.git`` or ``pyproject.toml`` wins.
    Raises ``SkillsUsageError`` when no marker exists anywhere up the tree.
    """
    current = (start or Path(__file__)).resolve()
    for ancestor in (current, *current.parents):
        if any((ancestor / marker).exists() for marker in _REPO_MARKERS):
            return ancestor
    raise SkillsUsageError(
        f"No repo marker ({', '.join(_REPO_MARKERS)}) found from {current}"
    )


def relpath(path: Path, skills_root: Path) -> str:
    """A skills-root-relative path when possible, else the absolute one."""
    try:
        return str(path.relative_to(skills_root))
    except ValueError:
        return str(path)


def assert_within_root(path: Path, root: Path) -> None:
    """Fail closed when a computed destination escapes the skills root."""
    try:
        contained = path.resolve().is_relative_to(root.resolve())
    except OSError:
        contained = False
    if not contained:
        raise SkillsUsageError(f"Refusing to write outside the skills root: {path}")


def find_skill_dir(skill: str, root: Path, in_archive: bool = False) -> Path | None:
    """Find a skill directory by name under root (optionally inside archive)."""
    search_root = (
        Path.home() / ".agents" / "skills" / ARCHIVE_DIRNAME if in_archive else root
    )
    if not search_root.is_dir():
        return None
    matches: list[Path] = []
    for p in search_root.rglob("SKILL.md"):
        if p.parent.name == skill:
            matches.append(p.parent)
    return min(matches) if matches else None


def set_field(
    skill_dir: Path,
    field: str,
    value: object,
    pack_root: Path | None = None,
) -> None:
    """Set a single field on a skill's record in the centralized ``.usage.json``."""
    skill_name = skill_dir.name
    path = (pack_root if pack_root is not None else default_pack_root()) / "usage.json"

    def work() -> None:
        data = _read_usage(path)
        item = _find_item(data, skill_name)
        if item is None:
            item = {"name": skill_name}
            data.setdefault("items", []).append(item)
        item[field] = value
        _write_usage(path, data)

    try:
        handle = path.with_name(path.name + ".lock").open("a+", encoding="utf-8")
    except OSError:
        work()
        return
    try:
        if _fcntl is not None:
            _fcntl.flock(handle.fileno(), _fcntl.LOCK_EX)
            work()
            _fcntl.flock(handle.fileno(), _fcntl.LOCK_UN)
    finally:
        handle.close()


def resolve_skill_dir(skill_ref: str, skills_root: Path) -> Path:
    """Resolve a category/skill or bare skill reference to its folder."""
    p = Path(skill_ref)
    candidates: list[Path] = []

    if p.is_absolute():
        candidates.append(p)
    else:
        if len(p.parts) == 2:
            candidates.append(skills_root / p)

        if len(p.parts) == 1:
            for category in _category_dirs(skills_root):
                candidates.append(category / p)

        candidates.append(Path.cwd() / p)
        candidates.append(skills_root / p)

    for candidate in candidates:
        candidate = Path(candidate).resolve()
        if candidate.is_dir() and (candidate / "SKILL.md").exists():
            return candidate

    raise SkillNotFoundError(
        f"Could not find skill directory with SKILL.md: {skill_ref}"
    )


def validate_category_name(name: str) -> None:
    if (
        not NAME_RE.match(name)
        or "--" in name
        or not (NAME_MIN <= len(name) <= NAME_MAX)
    ):
        raise CategoryNameError(
            "Category name must be lowercase a-z, 0-9, hyphens, 2-64 chars, "
            "no leading/trailing hyphen or double hyphen."
        )


def default_pack_root() -> Path:
    """Return the default pack root path.

    The skill pack lives at ``$HOME/.agents/skills`` on every host, not at
    the repo root where the CLI code itself sits. ``find_repo_root`` walked
    up from this module and landed in ``skill-authoring/tools/``, which has
    no ``SKILL.md`` files, so every verb reported an empty pack.
    """
    return Path.home() / ".agents" / "skills"


def resolve_lint_root(path_str: str) -> SkillsRoot | None:
    """Coerce a ``--path`` string into a ``SkillsRoot`` (Path → resolve → SkillsRoot).

    Returns ``None`` when *path_str* is empty, missing, or not an existing
    directory, so callers decide the failure signal (CLI: ``SkillsUsageError``;
    MCP: ``USAGE_ERROR`` result).
    """
    if not path_str:
        return None
    root = Path(path_str).resolve()
    if not root.is_dir():
        return None
    return SkillsRoot(root)


def iter_skill_mds(pack_root: Path) -> list[Path]:
    """Return each ``SKILL.md`` in the pack as a sorted list, by path."""
    if not pack_root.is_dir():
        return []
    found: list[Path] = []
    for category in sorted(pack_root.iterdir()):
        if not category.is_dir() or category.is_symlink():
            continue
        if category.name.startswith("."):
            continue
        if category.name in IGNORED_CATEGORY_DIRS:
            continue
        found.extend(sorted(category.glob("*/SKILL.md")))
    return sorted(found)


# ── Private helpers (local to this utility module) ──


def _read_usage(path: Path) -> dict:
    """Read ``usage.json``; always returns a dict with an ``items`` list."""
    import json

    if not path.is_file():
        return {"items": []}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {"items": []}
    if not isinstance(data, dict):
        return {"items": []}
    if not isinstance(data.get("items"), list):
        data["items"] = []
    return data


def _find_item(data: dict, name: str) -> dict | None:
    for item in data.get("items", []):
        if isinstance(item, dict) and item.get("name") == name:
            return item
    return None


def _write_usage(path: Path, data: dict) -> None:
    import json

    tmp = path.with_name(path.name + ".tmp")
    with tmp.open("w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(tmp, path)


def _category_dirs(skills_root: Path):
    # A host without a skill pack reports an empty catalog instead of
    # failing; read-only verbs render empty results.
    if not skills_root.is_dir():
        return

    for path in sorted(skills_root.iterdir()):
        if path.is_symlink() or not path.is_dir():
            continue
        if path.name.startswith("."):
            continue
        if path.name in IGNORED_CATEGORY_DIRS:
            continue
        yield path
