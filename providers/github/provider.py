"""GitHub provider for repositories, READMEs, wikis, issues, and releases.

Fetches repository content via the GitHub REST API and normalizes into
KnowledgeObject instances. Requires a GITHUB_TOKEN in .env.
"""

from datetime import UTC, datetime
from typing import Any

import httpx

from core.config import settings
from core.errors import NonRetryableError, ProviderAuthError, ProviderFetchError, RetryableError
from core.observability import get_logger
from core.provider import BaseProvider
from core.registry import ProviderRegistry
from core.schemas import Entity, KnowledgeObject, Reference

logger = get_logger("github_provider")

GITHUB_API = "https://api.github.com"


@ProviderRegistry.register
class GitHubProvider(BaseProvider):
    """Provider for GitHub repositories."""

    @property
    def provider_name(self) -> str:
        return "github"

    async def _api_request(self, url: str) -> dict[str, Any]:
        """Make an authenticated GitHub API request."""
        if not settings.has_github:
            raise ProviderAuthError("GitHub token not configured. Set GITHUB_TOKEN in .env")

        headers = {
            "Authorization": f"Bearer {settings.github_token}",
            "Accept": "application/vnd.github.v3+json",
            "User-Agent": "AutoPath/1.0",
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            try:
                resp = await client.get(url, headers=headers)
                resp.raise_for_status()
                return resp.json()  # type: ignore[no-any-return]
            except httpx.HTTPStatusError as e:
                if e.response.status_code == 404:
                    raise NonRetryableError(f"GitHub resource not found: {url}")
                if e.response.status_code == 403:
                    raise RetryableError(f"GitHub rate limited: {url}")
                raise ProviderFetchError(f"GitHub API error {e.response.status_code}: {url}")
            except httpx.RequestError as e:
                raise RetryableError(f"GitHub request failed: {e}")

    async def _fetch_raw(self, url: str) -> str:
        """Fetch raw content (README, files, etc.)."""
        headers = {
            "Authorization": f"Bearer {settings.github_token}",
            "User-Agent": "AutoPath/1.0",
        }
        async with httpx.AsyncClient(timeout=30.0, follow_redirects=True) as client:
            try:
                resp = await client.get(url, headers=headers)
                resp.raise_for_status()
                return resp.text
            except Exception as e:
                logger.warning("raw_fetch_failed", url=url, error=str(e))
                return ""

    async def discover(self) -> list[dict[str, Any]]:
        return [
            {"id": "github", "name": "GitHub Repositories", "type": "github"},
        ]

    async def fetch(
        self,
        source_id: str,
        limit: int | None = None,
        **kwargs: Any,
    ) -> list[KnowledgeObject]:
        repo = source_id  # e.g. "owner/repo"
        if "/" not in repo:
            raise NonRetryableError(
                f"Invalid repository format '{repo}'. Use 'owner/repo'."
            )

        kos: list[KnowledgeObject] = []

        # 1. Repository metadata
        repo_data = await self._api_request(f"{GITHUB_API}/repos/{repo}")
        ko = await self._repo_to_knowledge_object(repo_data)
        kos.append(ko)

        # 2. README
        readme_url = f"https://raw.githubusercontent.com/{repo}/main/README.md"
        readme_content = await self._fetch_raw(readme_url)
        if readme_content:
            kos.append(KnowledgeObject(
                id=f"github-{repo.replace('/', '-')}-readme",
                provider="github",
                source_url=f"https://github.com/{repo}#readme",
                title=f"{repo} — README",
                content_markdown=readme_content,
                topics=[repo],
                fetched_at=datetime.now(UTC),
            ))

        # 3. Releases (top N)
        releases = await self._api_request(
            f"{GITHUB_API}/repos/{repo}/releases?per_page={limit or 5}"
        )
        for rel in (releases if isinstance(releases, list) else []):  # type: ignore[var-annotated]
            kos.append(KnowledgeObject(
                id=f"github-{repo.replace('/', '-')}-release-{rel.get('tag_name', '')}",
                provider="github",
                source_url=rel.get("html_url", ""),
                title=rel.get("name") or rel.get("tag_name", ""),
                content_markdown=rel.get("body", ""),
                topics=[repo],
                fetched_at=datetime.now(UTC),
            ))

        return kos

    async def normalize(self, raw: dict[str, Any]) -> KnowledgeObject:
        repo = raw.get("full_name", "")
        return KnowledgeObject(
            id=f"github-{repo.replace('/', '-')}",
            provider="github",
            source_url=raw.get("html_url", ""),
            title=repo,
            content_markdown=raw.get("description", ""),
            topics=[repo],
            fetched_at=datetime.now(UTC),
        )

    async def _repo_to_knowledge_object(self, data: dict[str, Any]) -> KnowledgeObject:
        full_name = data.get("full_name", "")
        description = data.get("description") or ""
        language = data.get("language") or ""
        topics = data.get("topics", [])
        license_info = data.get("license")
        license_name = license_info.get("spdx_id", "") if license_info else ""

        readme_note = ""
        if data.get("has_wiki"):
            readme_note += "\n\n**Has Wiki**"

        content = (
            f"# {full_name}\n\n"
            f"{description}\n\n"
            f"**Language:** {language}\n"
            f"**Stars:** {data.get('stargazers_count', 0)}\n"
            f"**Forks:** {data.get('forks_count', 0)}\n"
            f"**Topics:** {', '.join(topics)}\n"
            f"**License:** {license_name}\n"
            f"**Open Issues:** {data.get('open_issues_count', 0)}"
            f"{readme_note}"
        )

        entities = [Entity(name=full_name, entity_type="repository")]
        if language:
            entities.append(Entity(name=language, entity_type="language"))
        for topic in topics:
            entities.append(Entity(name=topic, entity_type="topic"))

        return KnowledgeObject(
            id=f"github-{full_name.replace('/', '-')}",
            provider="github",
            source_url=data.get("html_url", ""),
            title=full_name,
            content_markdown=content,
            summary=description,
            entities=entities,
            concepts=topics,
            frameworks=[language] if language else [],
            references=[Reference(
                title=full_name,
                url=data.get("html_url", ""),
                source_type="code",
            )],
            topics=topics,
            fetched_at=datetime.now(UTC),
        )

    async def health_check(self) -> dict[str, Any]:
        if not settings.has_github:
            return {"status": "degraded", "message": "GITHUB_TOKEN not configured"}
        try:
            data = await self._api_request(f"{GITHUB_API}/rate_limit")
            remaining = data.get("rate", {}).get("remaining", 0)
            return {
                "status": "ok" if remaining > 0 else "degraded",
                "message": f"API requests remaining: {remaining}",
            }
        except Exception as e:
            return {"status": "down", "message": str(e)}
