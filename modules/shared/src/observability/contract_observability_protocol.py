"""Observability-domain capability contracts (AES contract layer, ABC traits).

One seam per observability-side capability: usage.
Capabilities implement these; the composition root injects them into
the agent. No import of sibling domain contracts — observability keeps
its own seams.

No implementation code here — ABCs only, bodies are ``...``.
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from shared.src.common.taxonomy_common_vo import (
    SkillName,
    SkillsRoot,
)
from shared.src.design.taxonomy_design_vo import TelemetryRow
from shared.src.observability.taxonomy_observability_constant import (
    GROK_HOME_ENV,
    MIN_SESSIONS_DEFAULT,
    MIN_TURNS_DEFAULT,
)
from shared.src.observability.taxonomy_observability_entity import (
    TraceSessionRecord,
)
from shared.src.observability.taxonomy_observability_vo import (
    GrokHome,
    TraceRunDir,
)


class ISkillsUsageProtocol(ABC):
    """Compute usage analytics, write ``usage.json``, and manage the sidecar."""

    @abstractmethod
    def write_usage(
        self,
        grok_home: GrokHome,
        run_dir: TraceRunDir,
        records: tuple[TraceSessionRecord, ...],
    ) -> list[dict]:
        """Compute per-skill usage analytics; write ``usage.json``; return items."""
        ...

    @abstractmethod
    def seed_record_if_missing(self, skill: SkillName, root: SkillsRoot) -> None:
        """Seed a baseline telemetry record for *skill* if none exists."""
        ...

    @abstractmethod
    def reanchor_clock(self, skill: SkillName, root: SkillsRoot) -> None:
        """Reset *skill*'s activity timestamps to now."""
        ...

    @abstractmethod
    def curated_report(self, root: SkillsRoot) -> tuple[TelemetryRow, ...]:
        """Return one telemetry row per skill, sorted by name."""
        ...

    @abstractmethod
    def record_use(self, skill: SkillName, root: SkillsRoot) -> None:
        """Bump the used_count counter for *skill*."""
        ...

    @abstractmethod
    def fold_used_count_into_usage(
        self,
        grok_home: GrokHome,
        run_dir: TraceRunDir,
        records: tuple[TraceSessionRecord, ...],
    ) -> None:
        """Fold per-skill ``used_count`` analytics into the pack ``usage.json``.

        Merges the run-dir ``usage.json`` analytics fields into the central
        pack ``usage.json`` (flat ``items[]``), preserving lifecycle fields.
        """
        ...


__all__ = [
    "ISkillsUsageProtocol",
]

_layer_symbols = {
    "ISkillsUsageProtocol": ISkillsUsageProtocol,
    "GROK_HOME_ENV": GROK_HOME_ENV,
    "MIN_SESSIONS_DEFAULT": MIN_SESSIONS_DEFAULT,
    "MIN_TURNS_DEFAULT": MIN_TURNS_DEFAULT,
}
