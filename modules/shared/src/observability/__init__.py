"""Skills-design shared kernel — observability layer.

Logging setup, colors, banners, and structured log helpers plus the
trace-domain contract, taxonomy, and value objects for the skills feature.
"""

from shared.src.observability.contract_observability_protocol import (
    ISkillsUsageProtocol,
)
from shared.src.observability.taxonomy_observability_constant import (
    GROK_HOME_ENV,
    MIN_SESSIONS_DEFAULT,
    MIN_TURNS_DEFAULT,
)
from shared.src.observability.taxonomy_observability_entity import (
    ScanResult,
    TraceSessionRecord,
)
from shared.src.observability.taxonomy_observability_vo import (
    GrokHome,
    TraceRunDir,
)
from shared.src.observability.utility_logging_setup import (
    BOLD,
    CYAN,
    DIM,
    RED,
    RESET,
    banner,
    err,
    info,
)

__all__ = [
    "BOLD",
    "CYAN",
    "DIM",
    "GROK_HOME_ENV",
    "MIN_SESSIONS_DEFAULT",
    "MIN_TURNS_DEFAULT",
    "RED",
    "RESET",
    "GrokHome",
    "ISkillsUsageProtocol",
    "ScanResult",
    "TraceRunDir",
    "TraceSessionRecord",
    "banner",
    "err",
    "info",
]
