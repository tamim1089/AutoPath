"""Tests for the ProviderRegistry."""

import pytest

from core.provider import BaseProvider
from core.registry import ProviderRegistry


class _MockProvider(BaseProvider):
    @property
    def provider_name(self) -> str:
        return "mock"

    async def discover(self) -> list[dict]:
        return [{"id": "mock-1", "name": "Mock Source", "type": "mock"}]

    async def fetch(self, source_id: str, **kwargs):
        return []

    async def normalize(self, raw: dict):
        raise NotImplementedError


class TestProviderRegistry:
    def setup_method(self):
        ProviderRegistry.clear()

    def test_register_and_get(self):
        ProviderRegistry.register(_MockProvider)
        provider = ProviderRegistry.get("mock")
        assert isinstance(provider, _MockProvider)
        assert provider.provider_name == "mock"

    def test_duplicate_registration_raises(self):
        ProviderRegistry.register(_MockProvider)
        with pytest.raises(ValueError, match="already registered"):
            ProviderRegistry.register(_MockProvider)

    def test_get_unknown_provider_raises(self):
        with pytest.raises(KeyError, match="Unknown provider 'nonexistent'"):
            ProviderRegistry.get("nonexistent")

    def test_list_providers(self):
        ProviderRegistry.register(_MockProvider)

        class _AnotherMock(BaseProvider):
            @property
            def provider_name(self) -> str:
                return "another_mock"

            async def discover(self) -> list[dict]:
                return []

            async def fetch(self, source_id: str, **kwargs):
                return []

            async def normalize(self, raw: dict):
                raise NotImplementedError

        ProviderRegistry.register(_AnotherMock)
        providers = ProviderRegistry.list_providers()
        assert "mock" in providers
        assert "another_mock" in providers

    def test_clear(self):
        ProviderRegistry.register(_MockProvider)
        ProviderRegistry.clear()
        assert ProviderRegistry.list_providers() == []
