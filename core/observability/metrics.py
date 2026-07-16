"""Prometheus metrics for AutoPath observability.

All pipeline metrics are defined here and imported by the components
that need them. Metrics are lazily registered on first access.
"""

from collections.abc import Callable
from functools import wraps
from typing import Any, TypeVar

from prometheus_client import Counter, Histogram

from ..config import settings

METRICS_PORT = settings.metrics_port

F = TypeVar("F", bound=Callable[..., Any])

# ─── Fetch metrics ─────────────────────────────────────────────────

fetch_duration_histogram = Histogram(
    "autopath_fetch_duration_seconds",
    "Time spent fetching from a provider",
    labelnames=["provider", "source_id"],
    buckets=(0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0, 60.0, 120.0),
)

fetch_result_counter = Counter(
    "autopath_fetch_results_total",
    "Fetch results by provider and status",
    labelnames=["provider", "status"],
)

# ─── Cache metrics ─────────────────────────────────────────────────

cache_hit_counter = Counter(
    "autopath_cache_hits_total",
    "Cache hits and misses by provider",
    labelnames=["provider", "hit"],
)

# ─── Knowledge Object metrics ──────────────────────────────────────

ko_counter = Counter(
    "autopath_knowledge_objects_total",
    "KnowledgeObjects created by provider",
    labelnames=["provider"],
)

# ─── Pipeline metrics ──────────────────────────────────────────────

pipeline_stage_duration = Histogram(
    "autopath_pipeline_stage_duration_seconds",
    "Time spent in each pipeline stage",
    labelnames=["stage"],
    buckets=(0.1, 0.5, 1.0, 5.0, 10.0, 30.0, 60.0, 120.0, 300.0),
)

pipeline_failure_counter = Counter(
    "autopath_pipeline_failures_total",
    "Pipeline failures by stage",
    labelnames=["stage"],
)

# ─── LLM usage metrics ─────────────────────────────────────────────

token_usage_counter = Counter(
    "autopath_llm_tokens_total",
    "LLM token usage by model and purpose",
    labelnames=["model", "purpose"],
)

# ─── Graph metrics ─────────────────────────────────────────────────

graph_node_counter = Counter(
    "autopath_graph_nodes_total",
    "Knowledge graph nodes added by type",
    labelnames=["node_type"],
)


def observe_fetch(provider: str, source_id: str) -> Callable[[F], F]:
    """Decorator to observe fetch duration and results."""
    def decorator(func: F) -> F:
        @wraps(func)
        async def wrapper(*args: Any, **kwargs: Any) -> Any:
            timer = fetch_duration_histogram.labels(
                provider=provider, source_id=source_id
            ).time()
            with timer:
                try:
                    result = await func(*args, **kwargs)
                    fetch_result_counter.labels(
                        provider=provider, status="success"
                    ).inc()
                    return result
                except Exception:
                    fetch_result_counter.labels(
                        provider=provider, status="error"
                    ).inc()
                    raise
        return wrapper  # type: ignore[return-value]
    return decorator
