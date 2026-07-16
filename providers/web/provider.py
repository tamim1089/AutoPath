"""Jina Reader-based web page provider.

Fetches web pages via Jina Reader API and normalizes them into
KnowledgeObject instances. Falls back to unauthenticated requests
if no API key is configured (rate-limited to ~20 req/min).
"""

import uuid
from datetime import UTC, datetime
from typing import Any

import httpx

from core.config import settings
from core.errors import ProviderFetchError
from core.observability import get_logger
from core.provider import BaseProvider
from core.registry import ProviderRegistry
from core.schemas import KnowledgeObject

logger = get_logger("web_provider")

JINA_READER_URL = "https://r.jina.ai"


@ProviderRegistry.register
class WebProvider(BaseProvider):
    """Provider for general web page content via Jina Reader."""

    @property
    def provider_name(self) -> str:
        return "web"

    async def discover(self) -> list[dict[str, Any]]:
        return [
            {"id": "jina_reader", "name": "Jina Reader (General Web)", "type": "web"},
        ]

    async def fetch(
        self,
        source_id: str,
        limit: int | None = None,
        **kwargs: Any,
    ) -> list[KnowledgeObject]:
        url = kwargs.get("url")
        if not url:
            raise ProviderFetchError("'url' is required in kwargs for WebProvider.fetch()")

        content = await self._fetch_url(url)
        ko = self._url_to_knowledge_object(url, content)
        return [ko]

    async def normalize(self, raw: dict[str, Any]) -> KnowledgeObject:
        url = raw.get("url", "")
        content = raw.get("content", "")
        title = raw.get("title", "")
        return KnowledgeObject(
            id=str(uuid.uuid4()),
            provider="web",
            source_url=url,
            title=title,
            content_markdown=content,
            fetched_at=datetime.now(UTC),
        )

    async def _fetch_url(self, url: str) -> str:
        """Fetch a URL via Jina Reader and return clean markdown."""
        reader_url = f"{JINA_READER_URL}/{url}"
        headers: dict[str, str] = {
            "Accept": "text/markdown",
            "X-With-Links-Summary": "true",
        }

        if settings.has_jina:
            headers["Authorization"] = f"Bearer {settings.jina_api_key}"

        async with httpx.AsyncClient(timeout=30.0) as client:
            try:
                response = await client.get(reader_url, headers=headers)
                response.raise_for_status()
                return response.text
            except httpx.HTTPStatusError as e:
                raise ProviderFetchError(
                    f"Jina Reader returned {e.response.status_code} for {url}"
                )
            except httpx.RequestError as e:
                raise ProviderFetchError(f"Request failed for {url}: {e}")

    def _url_to_knowledge_object(
        self,
        url: str,
        content: str,
    ) -> KnowledgeObject:
        """Convert fetched markdown content into a KnowledgeObject."""
        lines = content.strip().split("\n")
        title_line = lines[0] if lines else ""

        title = title_line.lstrip("#").strip() if title_line.startswith("#") else url

        return KnowledgeObject(
            id=str(uuid.uuid4()),
            provider="web",
            source_url=url,
            title=title,
            content_markdown=content,
            topics=[],
            fetched_at=datetime.now(UTC),
        )

    async def health_check(self) -> dict[str, Any]:
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                resp = await client.get(f"{JINA_READER_URL}/https://example.com")
                return {
                    "status": "ok" if resp.is_success else "degraded",
                    "message": f"Jina Reader responded with {resp.status_code}",
                }
        except Exception as e:
            return {"status": "down", "message": str(e)}
