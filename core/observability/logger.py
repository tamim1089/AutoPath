import structlog
from structlog.dev import ConsoleRenderer
from structlog.processors import JSONRenderer, TimeStamper

from ..config import settings


def get_logger(name: str | None = None) -> structlog.stdlib.BoundLogger:
    """Get a structured logger for the given module name.

    Uses structlog with JSON output by default. Falls back to console
    rendering for development convenience when running interactively.
    """
    structlog.configure(
        processors=[
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            TimeStamper(fmt="iso", key="timestamp"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.UnicodeDecoder(),
            JSONRenderer() if settings.log_level == "PRODUCTION" else ConsoleRenderer(),
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )
    return structlog.get_logger(name or __name__)  # type: ignore[no-any-return]
