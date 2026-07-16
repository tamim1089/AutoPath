"""Tests for the GraphStore interface and NetworkX implementation."""

import pytest

from core.graph import EntityNotFoundError, NetworkXGraphStore


@pytest.fixture
async def graph():
    g = NetworkXGraphStore()
    yield g
    await g.clear()


class TestNetworkXGraphStore:
    async def test_add_and_get_node(self, graph):
        await graph.add_node("python", "language", {"version": "3.12"})
        node = await graph.get_node("python")
        assert node is not None
        assert node["type"] == "language"
        assert node["version"] == "3.12"

    async def test_get_nonexistent_node(self, graph):
        node = await graph.get_node("nonexistent")
        assert node is None

    async def test_add_relation_and_get_neighbors(self, graph):
        await graph.add_node("python", "language")
        await graph.add_node("fastapi", "framework")
        await graph.add_relation("python", "fastapi", "depends_on")

        neighbors = await graph.get_neighbors("python")
        assert len(neighbors) == 1
        assert neighbors[0].target == "fastapi"
        assert neighbors[0].relation_type == "depends_on"

    async def test_get_neighbors_nonexistent_node(self, graph):
        with pytest.raises(EntityNotFoundError):
            await graph.get_neighbors("ghost")

    async def test_filter_neighbors_by_type(self, graph):
        await graph.add_node("a", "type_a")
        await graph.add_node("b", "type_b")
        await graph.add_node("c", "type_c")
        await graph.add_relation("a", "b", "connects")
        await graph.add_relation("a", "c", "different")

        neighbors = await graph.get_neighbors("a", relation_type="connects")
        assert len(neighbors) == 1
        assert neighbors[0].target == "b"

    async def test_shortest_path(self, graph):
        nodes = ["a", "b", "c", "d"]
        for n in nodes:
            await graph.add_node(n, "node")
        await graph.add_relation("a", "b", "connects")
        await graph.add_relation("b", "c", "connects")
        await graph.add_relation("c", "d", "connects")

        path = await graph.shortest_path("a", "d")
        assert path == ["a", "b", "c", "d"]

    async def test_shortest_path_no_path(self, graph):
        await graph.add_node("a", "node")
        await graph.add_node("b", "node")
        path = await graph.shortest_path("a", "b")
        assert path == []

    async def test_stats(self, graph):
        await graph.add_node("a", "node")
        await graph.add_node("b", "node")
        await graph.add_relation("a", "b", "connects")

        stats = await graph.stats()
        assert stats["nodes"] == 2
        assert stats["edges"] == 1

    async def test_clear(self, graph):
        await graph.add_node("a", "node")
        await graph.clear()
        stats = await graph.stats()
        assert stats["nodes"] == 0

    async def test_search_nodes(self, graph):
        await graph.add_node("python", "language")
        await graph.add_node("python-asyncio", "library")
        await graph.add_node("javascript", "language")

        results = await graph.search_nodes("python")
        assert len(results) == 2
