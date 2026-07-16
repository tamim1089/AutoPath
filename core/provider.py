from abc import ABC, abstractmethod
from collections.abc import AsyncGenerator
from typing import Any

from .schemas import KnowledgeObject


class BaseProvider(ABC):
    """Abstract interface for all AutoPath providers.

    Every external source (Telegram, GitHub, arXiv, RSS, etc.) must implement
    this interface. Providers output only KnowledgeObject instances and never
    communicate directly with downstream layers (writer, orchestrator, etc.).
    """

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """Unique identifier for this provider, e.g. 'telegram', 'github'."""

    @abstractmethod
    async def discover(self) -> list[dict[str, Any]]:
        """Discover available sources within this provider.

        Returns metadata about available channels, repos, feeds, etc.
        Each item in the list should contain at minimum:
          - id: unique identifier for the source
          - name: human-readable name
          - type: type of source
        """

    @abstractmethod
    async def fetch(
        self,
        source_id: str,
        limit: int | None = None,
        **kwargs: Any,
    ) -> list[KnowledgeObject]:
        """Fetch current content from a specific source.

        Returns zero or more KnowledgeObject instances representing
        the fetched content.

        Raises:
            NonRetryableError: if the source does not exist or access is denied.
            RetryableError: if a transient error occurs (network, rate limit).
        """

    async def watch(
        self,
        source_id: str,
    ) -> AsyncGenerator[KnowledgeObject, None]:
        """Stream new content from a source in real time.

        Optional — providers that don't support streaming should raise
        NotImplementedError.

        Yields KnowledgeObject instances as they become available.
        """
        raise NotImplementedError(f"{self.provider_name} does not support watch()")

    @abstractmethod
    async def normalize(self, raw: dict[str, Any]) -> KnowledgeObject:
        """Convert a raw source item into a canonical KnowledgeObject.

        This is the only method that understands the source's native format.
        Every other layer operates only on KnowledgeObject.
        """

    async def health_check(self) -> dict[str, Any]:
        """Check if the provider can connect to its source.

        Returns a dict with at minimum:
          - status: "ok" | "degraded" | "down"
          - message: human-readable status description
        """
        return {"status": "ok", "message": f"{self.provider_name} provider ready"}
