from pathlib import Path
from typing import Any

import networkx as nx

from .errors import EntityNotFoundError
from .interface import GraphRelation, GraphStore


class NetworkXGraphStore(GraphStore):
    """NetworkX-based in-memory graph store.

    Phase 1 implementation. Serializes to GraphML for persistence.
    Swappable with Neo4jGraphStore etc. via the GraphStore interface.
    """

    def __init__(self) -> None:
        self._graph = nx.DiGraph()

    async def add_node(
        self,
        node_id: str,
        node_type: str = "",
        properties: dict[str, Any] | None = None,
    ) -> None:
        attrs = {"type": node_type, **(properties or {})}
        self._graph.add_node(node_id, **attrs)

    async def add_relation(
        self,
        source: str,
        target: str,
        relation_type: str,
        weight: float = 1.0,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        self._graph.add_edge(
            source,
            target,
            relation_type=relation_type,
            weight=weight,
            **(metadata or {}),
        )

    async def get_neighbors(
        self,
        node_id: str,
        relation_type: str | None = None,
        max_depth: int = 1,
    ) -> list[GraphRelation]:
        if node_id not in self._graph:
            raise EntityNotFoundError(f"Node '{node_id}' not found")

        results: list[GraphRelation] = []
        for _, target, data in self._graph.edges(node_id, data=True):
            if relation_type and data.get("relation_type") != relation_type:
                continue
            results.append(
                GraphRelation(
                    source=node_id,
                    target=target,
                    relation_type=data.get("relation_type", ""),
                    weight=data.get("weight", 1.0),
                    metadata={
                        k: v for k, v in data.items()
                        if k not in ("relation_type", "weight")
                    },
                )
            )
        return results

    async def get_node(self, node_id: str) -> dict[str, Any] | None:
        if node_id not in self._graph:
            return None
        data = self._graph.nodes[node_id]
        return dict(data) if data else {"id": node_id}

    async def query(
        self,
        node_type: str | None = None,
        relation_type: str | None = None,
        limit: int = 100,
    ) -> list[GraphRelation]:
        results: list[GraphRelation] = []
        for u, v, data in self._graph.edges(data=True):
            if relation_type and data.get("relation_type") != relation_type:
                continue
            src_type = self._graph.nodes[u].get("type", "")
            if node_type and src_type != node_type:
                continue
            results.append(
                GraphRelation(
                    source=u,
                    target=v,
                    relation_type=data.get("relation_type", ""),
                    weight=data.get("weight", 1.0),
                    metadata={
                        k: v for k, v in data.items()
                        if k not in ("relation_type", "weight")
                    },
                )
            )
            if len(results) >= limit:
                break
        return results

    async def shortest_path(
        self,
        source: str,
        target: str,
        max_depth: int = 10,
    ) -> list[str]:
        try:
            path = nx.shortest_path(self._graph, source=source, target=target)
            return list(path)
        except (nx.NodeNotFound, nx.NetworkXNoPath):
            return []

    async def search_nodes(
        self,
        query: str,
        limit: int = 20,
    ) -> list[dict[str, Any]]:
        query_lower = query.lower()
        results: list[dict[str, Any]] = []
        for node_id, data in self._graph.nodes(data=True):
            if query_lower in node_id.lower():
                results.append({"id": node_id, **dict(data)})
                if len(results) >= limit:
                    break
        return results

    async def stats(self) -> dict[str, Any]:
        return {
            "nodes": self._graph.number_of_nodes(),
            "edges": self._graph.number_of_edges(),
            "density": nx.density(self._graph),
            "is_directed": self._graph.is_directed(),
        }

    async def export_graphml(self, path: str) -> None:
        nx.write_graphml(self._graph, Path(path))

    async def clear(self) -> None:
        self._graph.clear()
