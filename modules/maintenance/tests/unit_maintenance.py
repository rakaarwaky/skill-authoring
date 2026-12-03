"""Maintenance-module unit test (AES704).

Verifies the agent's op-handler dispatch and error propagation, the
merged prune capability (archive idle + purge old archives), and the
folded-in usage capability (scan_sessions, write_usage, fold, seed,
reanchor, curated_report, record_use).
"""

from __future__ import annotations

import json
import os
import shutil
import tempfile
from datetime import UTC, datetime, timedelta
from pathlib import Path

from maintenance.src.agent_maintenance_orchestrator import (
    SkillsMaintenanceAgent,
)
from maintenance.src.capabilities_skills_prune import SkillsPrune
from maintenance.src.capabilities_skills_usage import SkillsObservabilityUsage
from maintenance.src.taxonomy_maintenance_request import (
    MaintenanceRequest,
)
from maintenance.src.taxonomy_maintenance_response import (
    MaintenanceResponse,
)
from maintenance.src.utility_lifecycle_support import write_record
from shared.src.utility_skills_mutation import archive_root

# The archive tree is a shared global (~/.agents/skills/.archive); tests must
# clean up their category dirs so cases do not collide on the same slot.
_TEST_CATEGORY = "testcat"


def _cleanup_archive() -> None:
    shutil.rmtree(archive_root(None) / _TEST_CATEGORY, ignore_errors=True)


def test_unknown_verb_returns_usage_error() -> None:
    agent = SkillsMaintenanceAgent(prune=object())
    # Bypass the enum to exercise the agent's unknown-op guard.
    result = agent.execute(MaintenanceRequest(verb="bogus"))  # type: ignore[arg-type]
    assert isinstance(result, MaintenanceResponse)
    assert result.ok is False


def test_excluded_paths_includes_session() -> None:
    """UT-MAINTENANCE-002: .session is excluded from pack lifecycle walks."""
    from maintenance.src.utility_lifecycle_support import EXCLUDED_PATHS

    assert ".session" in EXCLUDED_PATHS


# ── Maintenance capability unit tests ──────────────────────────────────


def test_prune_report_includes_dry_run_flag() -> None:
    """UT-MAINTENANCE-001: prune report carries the dry_run flag."""
    prune = SkillsPrune()
    with tempfile.TemporaryDirectory() as tmp:
        pack_root = Path(tmp)
        archive_root(pack_root).mkdir(parents=True, exist_ok=True)
        report = prune.prune(root=pack_root, days=1, dry_run=True)
        assert report.dry_run is True

    report = prune.prune(root=pack_root, days=1, dry_run=False)
    assert report.dry_run is False


def _age_dir(skill_dir: Path, days: int) -> None:
    """Set a skill dir's mtime to *days* ago so purge TTL comparisons fire."""
    old = datetime.now(UTC) - timedelta(days=days)
    old_ts = old.timestamp()
    os.utime(skill_dir, (old_ts, old_ts))
    for child in skill_dir.rglob("*"):
        os.utime(child, (old_ts, old_ts))


def test_prune_archives_idle_and_purges_old_archives() -> None:
    """UT-MAINTENANCE-002: one prune call archives idle skills and purges old archives."""
    _cleanup_archive()
    prune = SkillsPrune()
    with tempfile.TemporaryDirectory() as tmp:
        pack_root = Path(tmp)
        arch_root = archive_root(pack_root)

        # A stale skill that should be archived (last activity 40 days ago).
        stale_dir = pack_root / _TEST_CATEGORY / "stale-skill"
        stale_dir.mkdir(parents=True, exist_ok=True)
        (stale_dir / "SKILL.md").write_text(
            "---\nname: stale-skill\n---\n", encoding="utf-8"
        )
        write_record(
            stale_dir,
            {
                "state": "active",
                "last_activity_at": (
                    datetime.now(UTC) - timedelta(days=40)
                ).isoformat(),
            },
            pack_root,
        )

        # An already-archived skill old enough to purge (archived 70 days ago,
        # dir mtime also 70 days ago so max(archived_at, mtime) is old).
        arch_old = arch_root / _TEST_CATEGORY / "old-skill"
        arch_old.mkdir(parents=True, exist_ok=True)
        (arch_old / "SKILL.md").write_text(
            "---\nname: old-skill\n---\n", encoding="utf-8"
        )
        write_record(
            arch_old,
            {
                "state": "archived",
                "archived_at": (datetime.now(UTC) - timedelta(days=70)).isoformat(),
            },
            pack_root,
        )
        _age_dir(arch_old, 70)

        try:
            report = prune.prune(root=pack_root, days=30, purge_days=60, dry_run=False)
            assert report.ok is True
            assert report.dry_run is False

            # stale-skill was archived.
            assert (arch_root / _TEST_CATEGORY / "stale-skill").is_dir()
            # old-skill was purged.
            assert not arch_old.exists()
        finally:
            _cleanup_archive()


def test_prune_keeps_freshly_archived() -> None:
    """UT-MAINTENANCE-002b: a freshly archived skill survives the purge pass."""
    _cleanup_archive()
    prune = SkillsPrune()
    with tempfile.TemporaryDirectory() as tmp:
        pack_root = Path(tmp)
        arch_root = archive_root(pack_root)

        stale_dir = pack_root / _TEST_CATEGORY / "stale-skill"
        stale_dir.mkdir(parents=True, exist_ok=True)
        (stale_dir / "SKILL.md").write_text(
            "---\nname: stale-skill\n---\n", encoding="utf-8"
        )
        write_record(
            stale_dir,
            {
                "state": "active",
                "last_activity_at": (
                    datetime.now(UTC) - timedelta(days=40)
                ).isoformat(),
            },
            pack_root,
        )

        try:
            # First prune archives stale-skill; second prune must not purge it
            # because it was just archived (mtime is recent).
            prune.prune(root=pack_root, days=30, purge_days=60, dry_run=False)
            assert (arch_root / _TEST_CATEGORY / "stale-skill").is_dir()

            prune.prune(root=pack_root, days=30, purge_days=60, dry_run=False)
            assert (arch_root / _TEST_CATEGORY / "stale-skill").is_dir()
        finally:
            _cleanup_archive()


def test_prune_purge_propagates_oserror() -> None:
    """UT-MAINTENANCE-003: prune lets OSError propagate from rmtree."""
    _cleanup_archive()
    prune = SkillsPrune()
    with tempfile.TemporaryDirectory() as tmp:
        pack_root = Path(tmp)
        arch_root = archive_root(pack_root)
        archived = arch_root / _TEST_CATEGORY / "stale-skill"
        archived.mkdir(parents=True, exist_ok=True)
        (archived / "SKILL.md").write_text(
            "---\nname: stale-skill\n---\n", encoding="utf-8"
        )
        write_record(
            archived,
            {
                "state": "archived",
                "archived_at": (datetime.now(UTC) - timedelta(days=70)).isoformat(),
            },
            pack_root,
        )
        _age_dir(archived, 70)

        # Make the parent directory read-only so rmtree cannot unlink the directory.
        archived.parent.chmod(0o555)
        try:
            prune.prune(root=pack_root, days=30, purge_days=60, dry_run=False)
        except OSError:
            return
        finally:
            archived.parent.chmod(0o755)
            _cleanup_archive()
    raise AssertionError("expected OSError from rmtree without ignore_errors=True")


# ── Usage capability unit tests (ported from observability) ──────────────


def test_write_usage_writes_usage_json(tmp_path) -> None:
    """UT-OBS-013: SkillsObservabilityUsage.write_usage writes usage.json to run_dir."""
    from maintenance.src.taxonomy_observability_entity import (
        TraceSessionRecord,
    )

    usage = SkillsObservabilityUsage()
    run_dir = str(tmp_path / "usage-run")
    Path(run_dir).mkdir(parents=True, exist_ok=True)

    records: tuple[TraceSessionRecord, ...] = ()
    usage.write_usage("$HOME/.grok", run_dir, records)

    assert (Path(run_dir) / "usage.json").is_file()
    data = json.loads((Path(run_dir) / "usage.json").read_text())
    assert "items" in data
    assert "kept_sessions" in data


def test_scan_sessions_writes_session_records(tmp_path) -> None:
    """UT-MAINT-005: usage's own scan_sessions writes .session/ + manifest.json + usage.json."""
    from maintenance.src.taxonomy_observability_entity import ScanResult

    usage = SkillsObservabilityUsage()
    run_dir = str(tmp_path / "run")
    Path(run_dir).mkdir(parents=True, exist_ok=True)

    # Empty grok_home — no sessions, but scan_sessions should still work.
    scan_result = usage.scan_sessions(str(tmp_path / "grok"), run_dir)

    assert isinstance(scan_result, ScanResult)
    assert scan_result.sessions_seen == 0
    assert len(scan_result.records) == 0
    assert (Path(run_dir) / "manifest.json").is_file()
    assert (Path(run_dir) / ".session").is_dir()

    # No phrase.json or memory.json involvement.
    assert not (Path(run_dir) / "phrase.json").exists()
    assert not (Path(run_dir) / "memory.json").exists()

    # write_usage after scan_sessions.
    usage.write_usage("$HOME/.grok", run_dir, scan_result.records)
    assert (Path(run_dir) / "usage.json").is_file()


def test_scan_sessions_usage_action_writes_usage_not_phrases(tmp_path) -> None:
    """UT-OBS-009: usage's own scan_sessions + write_usage writes usage.json, not phrase.json."""

    usage = SkillsObservabilityUsage()
    run_dir = str(tmp_path / "run")
    Path(run_dir).mkdir(parents=True, exist_ok=True)

    scan_result = usage.scan_sessions(str(tmp_path / "grok"), run_dir)
    usage.write_usage("$HOME/.grok", run_dir, scan_result.records)

    assert (Path(run_dir) / "usage.json").is_file()
    assert not (Path(run_dir) / "phrase.json").exists()


def test_fold_used_count_into_sidecar_seeds_analytics(tmp_path, monkeypatch) -> None:
    """UT-OBS-008: SkillsObservabilityUsage.fold_used_count_into_usage writes sessions/last_used/via fields."""
    sidecar = tmp_path / "usage.json"
    sidecar.parent.mkdir(parents=True, exist_ok=True)
    sidecar.write_text(
        json.dumps(
            {
                "items": [
                    {
                        "name": "my-skill",
                        "state": "active",
                        "pinned": False,
                    }
                ]
            }
        )
    )
    monkeypatch.setattr(
        "maintenance.src.capabilities_skills_usage.pack_usage_path",
        lambda pack_root=None: sidecar,
    )
    usage_dir = tmp_path / "run"
    usage_dir.mkdir()
    (usage_dir / "usage.json").write_text(
        json.dumps(
            {
                "items": [
                    {
                        "kind": "skill",
                        "name": "my-skill",
                        "used_count": 5,
                        "sessions": ["s1", "s2"],
                        "last_used": "2026-11-20T10:00:00+00:00",
                        "via": {"skill_file_read": 3, "slash": 2},
                    }
                ]
            }
        )
    )

    usage = SkillsObservabilityUsage()
    usage.fold_used_count_into_usage(str(tmp_path), str(usage_dir), ())

    written = json.loads(sidecar.read_text())
    rec = next(i for i in written["items"] if i["name"] == "my-skill")
    assert rec["used_count"] == 5
    assert rec["sessions"] == ["s1", "s2"]
    assert rec["last_used"] == "2026-11-20T10:00:00+00:00"
    assert rec["via"] == {"skill_file_read": 3, "slash": 2}
    # Lifecycle fields preserved.
    assert rec["state"] == "active"
    assert rec["pinned"] is False


def test_seed_record_if_missing_creates_baseline(tmp_path, monkeypatch) -> None:
    """UT-OBS-018: seed_record_if_missing creates a baseline record if skill not present."""
    sidecar = tmp_path / "usage.json"
    sidecar.write_text(
        json.dumps({"items": [{"name": "existing-skill", "state": "active"}]})
    )
    monkeypatch.setattr(
        "maintenance.src.capabilities_skills_usage.pack_usage_path",
        lambda pack_root=None: sidecar,
    )

    usage = SkillsObservabilityUsage()
    usage.seed_record_if_missing("new-skill", str(tmp_path))

    data = json.loads(sidecar.read_text())
    new_rec = next(i for i in data["items"] if i["name"] == "new-skill")
    assert new_rec["state"] == "active"
    assert new_rec["used_count"] == 0
    ex_rec = next(i for i in data["items"] if i["name"] == "existing-skill")
    assert ex_rec == {"name": "existing-skill", "state": "active"}

    # Calling again does not overwrite existing record
    new_rec["used_count"] = 42
    sidecar.write_text(json.dumps(data))
    usage.seed_record_if_missing("new-skill", str(tmp_path))
    data2 = json.loads(sidecar.read_text())
    new_rec2 = next(i for i in data2["items"] if i["name"] == "new-skill")
    assert new_rec2["used_count"] == 42


def test_reanchor_clock_updates_timestamps(tmp_path, monkeypatch) -> None:
    """UT-OBS-019: reanchor_clock updates last_activity_at and activity_window_start."""
    sidecar = tmp_path / "usage.json"
    sidecar.write_text(
        json.dumps(
            {
                "items": [
                    {
                        "name": "my-skill",
                        "state": "active",
                        "last_activity_at": "2026-01-01T00:00:00+00:00",
                        "activity_window_start": "2026-01-01T00:00:00+00:00",
                    }
                ]
            }
        )
    )
    monkeypatch.setattr(
        "maintenance.src.capabilities_skills_usage.pack_usage_path",
        lambda pack_root=None: sidecar,
    )

    usage = SkillsObservabilityUsage()
    usage.reanchor_clock("my-skill", str(tmp_path))

    data = json.loads(sidecar.read_text())
    rec = next(i for i in data["items"] if i["name"] == "my-skill")
    assert rec["last_activity_at"] > "2026-01-01T00:00:00+00:00"
    assert rec["activity_window_start"] > "2026-01-01T00:00:00+00:00"


def test_curated_report_returns_rows(tmp_path, monkeypatch) -> None:
    """UT-OBS-020: curated_report returns sorted TelemetryRow objects for pack skills."""
    skill_a_dir = tmp_path / "general" / "skill-a"
    skill_a_dir.mkdir(parents=True)
    (skill_a_dir / "SKILL.md").write_text("---\nname: skill-a\n---\n")

    skill_b_dir = tmp_path / "general" / "skill-b"
    skill_b_dir.mkdir(parents=True)
    (skill_b_dir / "SKILL.md").write_text("---\nname: skill-b\n---\n")

    sidecar = tmp_path / "usage.json"
    sidecar.write_text(
        json.dumps(
            {
                "items": [
                    {
                        "name": "skill-a",
                        "state": "active",
                        "pinned": True,
                        "used_count": 10,
                    }
                ]
            }
        )
    )
    monkeypatch.setattr(
        "maintenance.src.capabilities_skills_usage.pack_usage_path",
        lambda pack_root=None: sidecar,
    )

    usage = SkillsObservabilityUsage()
    rows = usage.curated_report(str(tmp_path))

    assert len(rows) == 2
    row_a = next(r for r in rows if r.name == "skill-a")
    row_b = next(r for r in rows if r.name == "skill-b")
    assert row_a.name == "skill-a"
    assert row_a.pinned is True
    assert row_a.used_count == 10
    assert row_b.name == "skill-b"
    assert row_b.pinned is False
    assert row_b.used_count == 0


def test_record_use_bumps_used_count(tmp_path, monkeypatch) -> None:
    """UT-OBS-021: record_use increments used_count in usage.json."""
    sidecar = tmp_path / "usage.json"
    sidecar.write_text(
        json.dumps(
            {
                "items": [
                    {
                        "name": "my-skill",
                        "state": "active",
                        "used_count": 3,
                    }
                ]
            }
        )
    )
    monkeypatch.setattr(
        "maintenance.src.capabilities_skills_usage.pack_usage_path",
        lambda pack_root=None: sidecar,
    )

    usage = SkillsObservabilityUsage()
    usage.record_use("my-skill", str(tmp_path))

    data = json.loads(sidecar.read_text())
    rec = next(i for i in data["items"] if i["name"] == "my-skill")
    assert rec["used_count"] == 4
    assert rec["last_activity_at"] is not None
    assert rec["state"] == "active"
    assert rec["pinned"] is False


def test_baseline_record_defaults() -> None:
    """UT-OBS-010: _baseline_record() returns the canonical default fields."""
    from maintenance.src.utility_lifecycle_support import _baseline_record

    rec = _baseline_record()
    assert rec["state"] == "active"
    assert rec["pinned"] is False
    assert isinstance(rec["created_by"], str) and rec["created_by"]
    assert isinstance(rec["created_at"], str) and rec["created_at"]
    assert rec["first_seen_at"] == rec["created_at"]
    assert rec["last_activity_at"] == rec["created_at"]
    assert rec["archived_at"] == ""
    assert rec["used_count"] == 0
    assert (
        isinstance(rec["activity_window_start"], str) and rec["activity_window_start"]
    )
    assert rec["sessions"] == []
    assert rec["last_used"] is None
    assert rec["via"] == {}


def test_normalize_preserves_baseline_defaults() -> None:
    """UT-OBS-011: _normalize() keeps missing fields at baseline defaults."""
    from maintenance.src.utility_lifecycle_support import (
        _baseline_record,
        _normalize,
    )

    baseline = _baseline_record()
    rec = _normalize({"name": "only-name-provided"})
    # All baseline defaults are preserved.
    assert rec["state"] == baseline["state"]
    assert rec["pinned"] == baseline["pinned"]
    assert rec["created_by"] == baseline["created_by"]
    assert rec["used_count"] == baseline["used_count"]
    assert rec["sessions"] == []
    assert rec["last_used"] is None
    assert rec["via"] == {}


def test_agent_usage_handler_routes_to_capability(tmp_path) -> None:
    """UT-MAINT-005: SkillsMaintenanceAgent._execute_usage routes to usage capability."""
    from maintenance.src.taxonomy_observability_entity import ScanResult

    class FakeUsage:
        def scan_sessions(self, grok_home, run_dir):
            return ScanResult(records=(), sessions_seen=0)

        def write_usage(self, grok_home, run_dir, records):
            return []

        def fold_used_count_into_usage(self, grok_home, run_dir, records):
            pass

        def seed_record_if_missing(self, skill, root):
            pass

        def reanchor_clock(self, skill, root):
            pass

        def curated_report(self, root):
            return ()

        def record_use(self, skill, root):
            pass

    agent = SkillsMaintenanceAgent(usage=FakeUsage())
    run_dir = str(tmp_path / "run")
    result = agent.execute(
        MaintenanceRequest(
            verb="usage",
            flags={"grok_home": "$HOME/.grok", "run_dir": run_dir},
        )
    )
    assert result.ok
    assert result.message.startswith("Usage scanned")


# ── Status orchestrator-path regression tests ─────────────────────────


class _FakeUsageForStatus:
    """Minimal ISkillsUsageProtocol fake that returns real TelemetryRows."""

    def __init__(self, rows):
        self._rows = rows

    def scan_sessions(self, grok_home, run_dir):
        from maintenance.src.taxonomy_observability_entity import ScanResult

        return ScanResult(records=(), sessions_seen=0)

    def write_usage(self, grok_home, run_dir, records):
        return []

    def fold_used_count_into_usage(self, grok_home, run_dir, records):
        pass

    def seed_record_if_missing(self, skill, root):
        pass

    def reanchor_clock(self, skill, root):
        pass

    def curated_report(self, root):
        return self._rows

    def record_use(self, skill, root):
        pass


def _make_rows():
    from design.src.taxonomy_design_vo import TelemetryRow

    return (
        TelemetryRow(
            name="skill-a",
            state="active",
            pinned=False,
            created_by="agent",
            created_at=None,
            first_seen_at=None,
            last_activity_at=None,
            archived_at=None,
            used_count=3,
            activity_window_start=None,
        ),
        TelemetryRow(
            name="skill-b",
            state="stale",
            pinned=True,
            created_by="agent",
            created_at=None,
            first_seen_at=None,
            last_activity_at=None,
            archived_at=None,
            used_count=0,
            activity_window_start=None,
        ),
    )


def test_status_orchestrator_path_carries_telemetry_rows(tmp_path) -> None:
    """UT-MAINT-STATUS-001: _execute_status returns full TelemetryRow objects in records.

    Regression: records used to be ``tuple(r.name for r in report)`` — bare
    strings — so the CLI/MCP renderers fell through to ``getattr`` defaults
    and printed ``unknown: active`` for every skill.
    """
    from design.src.taxonomy_design_vo import TelemetryRow

    rows = _make_rows()
    agent = SkillsMaintenanceAgent(usage=_FakeUsageForStatus(rows))
    result = agent.execute(MaintenanceRequest(verb="status", root=str(tmp_path)))

    assert result.ok is True
    assert len(result.records) == 2
    # Every record must be a TelemetryRow, not a bare string.
    for rec in result.records:
        assert isinstance(rec, TelemetryRow)
    row_a = result.records[0]
    row_b = result.records[1]
    assert isinstance(row_a, TelemetryRow)
    assert isinstance(row_b, TelemetryRow)
    assert row_a.name == "skill-a"
    assert row_a.state == "active"
    assert row_a.pinned is False
    assert row_b.name == "skill-b"
    assert row_b.state == "stale"
    assert row_b.pinned is True


def test_status_cli_render_shows_state_and_pinned(tmp_path, capsys) -> None:
    """UT-MAINT-STATUS-002: CLI _render_status shows 'name: state (pinned)' rows.

    Runs the full orchestrator path (SkillsMaintenanceAgent →
    MaintenanceResponse → _maintenance_response_to_result → SkillsResult →
    _render_status) and asserts the rendered text carries real state/pinned
    instead of the old ``unknown: active``.
    """
    from root_skills_container import _maintenance_response_to_result
    from design.src.taxonomy_design_request import SkillsOp

    rows = _make_rows()
    agent = SkillsMaintenanceAgent(usage=_FakeUsageForStatus(rows))
    response = agent.execute(MaintenanceRequest(verb="status", root=str(tmp_path)))

    # Use the real conversion helper so the test covers the actual seam.
    skills_result = _maintenance_response_to_result(response, SkillsOp.STATUS)

    # Invoke the CLI renderer directly.
    from cli.src.surface_skills_command import _render_status

    exit_code = _render_status(skills_result)
    captured = capsys.readouterr()

    assert exit_code == 0
    assert "skill-a: active" in captured.out
    assert "skill-b: stale (pinned)" in captured.out
    # The old buggy output would have been "unknown: active" for both rows.
    assert "unknown" not in captured.out


def test_status_mcp_render_shows_state_and_pinned(tmp_path) -> None:
    """UT-MAINT-STATUS-003: MCP _render_status_records shows 'name: state (pinned)'.

    Regression for the MCP side: the adapter's _render_status_records must
    render real TelemetryRow data, not fall through to string defaults.
    """
    from mcp.src.surface_mcp_command import SkillsMcpAdapter
    from design.src.taxonomy_design_request import SkillsOp
    from design.src.taxonomy_design_response import SkillsResult

    rows = _make_rows()
    result = SkillsResult(ok=True, op=SkillsOp.STATUS, records=rows)

    # _render_status_records is a @staticmethod — call on the class directly.
    text = SkillsMcpAdapter._render_status_records(result.records)
    assert "skill-a: active" in text
    assert "skill-b: stale (pinned)" in text
    assert "unknown" not in text


# ── usage.json writer normalisation tests ─────────────────────────────


def test_write_usage_writes_indented_json(tmp_path, monkeypatch) -> None:
    """UT-MAINT-USAGE-WRITE-001: pack usage.json writer emits indent-2 multi-line output.

    After the writer normalisation, every ``json.dump`` of the pack
    ``usage.json`` must use ``indent=2`` so the file is human-readable
    and diff-friendly. Compact single-line output must not appear.
    """
    from maintenance.src.utility_lifecycle_support import write_record

    pack_root = tmp_path / "pack"
    pack_root.mkdir()
    skill_dir = pack_root / "testcat" / "my-skill"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text("---\nname: my-skill\n---\n")

    write_record(skill_dir, {"state": "active", "pinned": False}, pack_root)

    usage_file = pack_root / "usage.json"
    assert usage_file.is_file()
    text = usage_file.read_text()
    # Must be multi-line (indent-2), not a single compact line.
    assert "\n  " in text, "usage.json must be indented multi-line, not compact"
    # Must have a trailing newline.
    assert text.endswith("\n"), "usage.json must end with a trailing newline"
    # Must be valid JSON that round-trips.
    data = json.loads(text)
    assert "items" in data
    assert any(i["name"] == "my-skill" for i in data["items"])


def test_write_usage_idempotent(tmp_path, monkeypatch) -> None:
    """UT-MAINT-USAGE-WRITE-002: writing usage.json twice yields byte-identical files.

    The writer is idempotent: running the fold/write twice on the same
    data must produce a byte-identical file (no drift in key order or
    whitespace between runs).
    """
    from maintenance.src.utility_lifecycle_support import write_record

    pack_root = tmp_path / "pack"
    pack_root.mkdir()
    skill_dir = pack_root / "testcat" / "idem-skill"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text("---\nname: idem-skill\n---\n")

    record = {"state": "active", "pinned": False, "used_count": 7}
    write_record(skill_dir, record, pack_root)
    first_bytes = (pack_root / "usage.json").read_bytes()

    # Second write with the same record — must be byte-identical.
    write_record(skill_dir, record, pack_root)
    second_bytes = (pack_root / "usage.json").read_bytes()

    assert first_bytes == second_bytes, "usage.json write must be idempotent"


def test_set_field_writes_indented_usage_json(tmp_path) -> None:
    """UT-MAINT-USAGE-WRITE-003: set_field (SkillsPiner path) emits indent-2 usage.json.

    Covers the utility_common_skills._write_usage writer, used by
    set_field → SkillsPiner.pin/unpin. Distinct from the
    utility_lifecycle_support._atomic_write_json path covered by
    UT-MAINT-USAGE-WRITE-001/002.
    """
    from shared.src.utility_common_skills import set_field

    pack_root = tmp_path / "pack"
    pack_root.mkdir()
    skill_dir = pack_root / "testcat" / "pin-skill"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text("---\nname: pin-skill\n---\n")

    set_field(skill_dir, "pinned", True, pack_root)

    usage_file = pack_root / "usage.json"
    assert usage_file.is_file()
    text = usage_file.read_text()
    # Must be multi-line (indent-2), not a single compact line.
    assert "\n  " in text, "set_field usage.json must be indented multi-line"
    # Must have a trailing newline.
    assert text.endswith("\n"), "set_field usage.json must end with a trailing newline"
    # Must round-trip via json.loads with the expected value.
    data = json.loads(text)
    rec = next(i for i in data["items"] if i["name"] == "pin-skill")
    assert rec["pinned"] is True


def test_set_field_idempotent(tmp_path) -> None:
    """UT-MAINT-USAGE-WRITE-004: set_field writing twice yields byte-identical files."""
    from shared.src.utility_common_skills import set_field

    pack_root = tmp_path / "pack"
    pack_root.mkdir()
    skill_dir = pack_root / "testcat" / "idem-pin"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text("---\nname: idem-pin\n---\n")

    set_field(skill_dir, "pinned", True, pack_root)
    first_bytes = (pack_root / "usage.json").read_bytes()

    set_field(skill_dir, "pinned", True, pack_root)
    second_bytes = (pack_root / "usage.json").read_bytes()

    assert first_bytes == second_bytes, "set_field usage.json write must be idempotent"
