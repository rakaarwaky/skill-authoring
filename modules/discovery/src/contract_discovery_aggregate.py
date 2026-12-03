from abc import ABC, abstractmethod

from discovery.src.contract_discovery_protocol import (
    ISkillsCatalogProtocol,
    ISkillsDiscoverProtocol,
    ISkillsListerProtocol,
    ISkillsReaderProtocol,
)
from discovery.src.taxonomy_discovery_request import DiscoveryRequest
from discovery.src.taxonomy_discovery_response import DiscoveryResponse

__all__ = [
    "ISkillsCatalogProtocol",
    "ISkillsDiscoverProtocol",
    "ISkillsDiscoveryAggregate",
    "ISkillsListerProtocol",
    "ISkillsReaderProtocol",
]


class ISkillsDiscoveryAggregate(ABC):
    """Single entry point over discovery-side ops; the agent dispatches internally."""

    @abstractmethod
    def execute(self, request: DiscoveryRequest) -> DiscoveryResponse:
        """Run the request the surface/root/CLI asked for; return the response."""
        ...
