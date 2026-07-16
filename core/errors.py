class AutoPathError(Exception):
    """Base exception for all AutoPath errors."""


class RetryableError(AutoPathError):
    """A transient error that may succeed if retried.

    Examples: network timeout, rate limit exceeded, temporary service outage.
    """


class NonRetryableError(AutoPathError):
    """A permanent error that will not succeed on retry.

    Examples: source not found, authentication failure, invalid input.
    """


class ProviderNotFoundError(NonRetryableError):
    """Requested provider is not registered."""


class ProviderFetchError(RetryableError):
    """Failed to fetch data from a provider."""


class ProviderAuthError(NonRetryableError):
    """Provider authentication failure."""


class ConfigurationError(NonRetryableError):
    """Missing or invalid configuration."""


class ValidationError(NonRetryableError):
    """Data failed validation."""
