"""Tests for the GitHub provider.

Uses mocked HTTP responses to avoid live API calls.
"""

import pytest
from unittest.mock import AsyncMock, patch

from core.schemas import KnowledgeObject
from providers.github.provider import GitHubProvider


class TestGitHubProvider:
    @pytest.fixture
    def provider(self):
        return GitHubProvider()

    @pytest.mark.asyncio
    async def test_provider_name(self, provider):
        assert provider.provider_name == "github"

    @pytest.mark.asyncio
    async def test_discover(self, provider):
        sources = await provider.discover()
        assert len(sources) > 0
        assert sources[0]["type"] == "github"

    @pytest.mark.asyncio
    async def test_normalize(self, provider):
        raw = {
            "full_name": "tamim1089/AutoPath",
            "html_url": "https://github.com/tamim1089/AutoPath",
            "description": "A knowledge operating system",
        }
        ko = await provider.normalize(raw)
        assert isinstance(ko, KnowledgeObject)
        assert ko.provider == "github"
        assert "tamim1089/AutoPath" in ko.title

    @pytest.mark.asyncio
    async def test_fetch_invalid_repo(self, provider):
        with pytest.raises(Exception, match="Invalid repository"):
            await provider.fetch("not-a-valid-repo-format")

    @pytest.mark.asyncio
    async def test_health_check_no_token(self, provider):
        with patch("core.config.settings.github_token", ""):
            result = await provider.health_check()
            assert result["status"] == "degraded"

    @pytest.mark.asyncio
    async def test_repo_to_knowledge_object(self, provider):
        data = {
            "full_name": "test/repo",
            "html_url": "https://github.com/test/repo",
            "description": "A test repo",
            "language": "Python",
            "topics": ["testing", "automation"],
            "stargazers_count": 42,
            "forks_count": 10,
            "open_issues_count": 3,
            "license": {"spdx_id": "MIT"},
            "has_wiki": True,
        }
        ko = await provider._repo_to_knowledge_object(data)
        assert ko.provider == "github"
        assert len(ko.entities) == 4  # repo + language + 2 topics
        assert "Python" in [e.name for e in ko.entities]
        assert "testing" in ko.concepts
