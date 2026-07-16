from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .provider import BaseProvider


class ProviderRegistry:
    """Central registry for all AutoPath providers.

    Providers self-register and are accessed by name. The registry is
    the only entry point the orchestrator needs — it never imports
    specific provider modules directly.

    Usage:
        @ProviderRegistry.register
        class MyProvider(BaseProvider): ...

        provider = ProviderRegistry.get("my_provider")
    """

    _providers: dict[str, type["BaseProvider"]] = {}

    @classmethod
    def register(cls, provider_cls: type["BaseProvider"]) -> type["BaseProvider"]:
        """Register a provider class. Can be used as a decorator."""
        instance = provider_cls()
        name = instance.provider_name
        if name in cls._providers:
            raise ValueError(f"Provider '{name}' is already registered")
        cls._providers[name] = provider_cls
        return provider_cls

    @classmethod
    def get(cls, name: str) -> "BaseProvider":
        """Get an instance of a registered provider by name.

        Raises:
            KeyError: if the provider is not registered.
        """
        if name not in cls._providers:
            available = ", ".join(sorted(cls._providers.keys()))
            raise KeyError(
                f"Unknown provider '{name}'. Available providers: [{available}]"
            )
        return cls._providers[name]()

    @classmethod
    def list_providers(cls) -> list[str]:
        """Return sorted list of all registered provider names."""
        return sorted(cls._providers.keys())

    @classmethod
    def clear(cls) -> None:
        """Clear all registrations (useful for testing)."""
        cls._providers.clear()
