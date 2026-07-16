from abc import ABC, abstractmethod
from typing import Any

from pydantic import BaseModel


class GraphRelation(BaseModel):
    source: str
    target: str
    relation_type: str
    weight: float = 1.0
    metadata: dict[str, Any] = {}


class GraphStore(ABC):
    """Abstract interface for knowledge graph storage.

    All business logic depends on this interface, never on a concrete
    implementation. Swap NetworkX for Neo4j, Memgraph, or Dgraph by
    implementing this same interface.
    """

    @abstractmethod
    async def add_node(
        self,
        node_id: str,
        node_type: str = "",
        properties: dict[str, Any] | None = None,
    ) -> None:
        """Add or update a node in the graph."""

    @abstractmethod
    async def add_relation(
        self,
        source: str,
        target: str,
        relation_type: str,
        weight: float = 1.0,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        """Add a directed relation between two nodes."""

    @abstractmethod
    async def get_neighbors(
        self,
        node_id: str,
        relation_type: str | None = None,
        max_depth: int = 1,
    ) -> list[GraphRelation]:
        """Get neighboring nodes and relations."""

    @abstractmethod
    async def get_node(self, node_id: str) -> dict[str, Any] | None:
        """Get a node's properties by ID. Returns None if not found."""

    @abstractmethod
    async def query(
        self,
        node_type: str | None = None,
        relation_type: str | None = None,
        limit: int = 100,
    ) -> list[GraphRelation]:
        """Query the graph by node type and/or relation type."""

    @abstractmethod
    async def shortest_path(
        self,
        source: str,
        target: str,
        max_depth: int = 10,
    ) -> list[str]:
        """Find the shortest path between two nodes. Returns list of node IDs."""

    @abstractmethod
    async def search_nodes(
        self,
        query: str,
        limit: int = 20,
    ) -> list[dict[str, Any]]:
        """Search nodes by name or property value."""

    @abstractmethod
    async def stats(self) -> dict[str, Any]:
        """Return graph statistics (node count, edge count, etc.)."""

    @abstractmethod
    async def export_graphml(self, path: str) -> None:
        """Export the graph to GraphML format for external tools."""

    @abstractmethod
    async def clear(self) -> None:
        """Remove all nodes and relations."""
