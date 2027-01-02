"""Tests for DFS-based directed and undirected cycle detection."""

import pytest

from dsa.graphs import Graph
from dsa.graphs.cycle_detection import (
    has_cycle,
    has_directed_cycle,
    has_undirected_cycle,
)


class TestUndirectedCycleDetection:
    def test_acyclic_tree(self) -> None:
        graph: Graph[str] = Graph()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")
        assert not has_undirected_cycle(graph)
        assert not has_cycle(graph)

    def test_detects_triangle(self) -> None:
        graph: Graph[str] = Graph()
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        graph.add_edge("C", "A")
        assert has_undirected_cycle(graph)

    def test_detects_self_loop(self) -> None:
        graph: Graph[str] = Graph()
        graph.add_edge("A", "A")
        assert has_undirected_cycle(graph)

    def test_checks_disconnected_components(self) -> None:
        graph: Graph[str] = Graph()
        graph.add_edge("A", "B")
        graph.add_vertex("isolated")
        graph.add_edge("X", "Y")
        graph.add_edge("Y", "Z")
        graph.add_edge("Z", "X")
        assert has_undirected_cycle(graph)

    def test_acyclic_disconnected_graph_and_isolated_vertex(self) -> None:
        graph: Graph[str] = Graph()
        graph.add_edge("A", "B")
        graph.add_edge("C", "D")
        graph.add_vertex("isolated")
        assert not has_undirected_cycle(graph)

    def test_empty_graph(self) -> None:
        assert not has_undirected_cycle(Graph())

    def test_single_vertex_without_loop(self) -> None:
        graph: Graph[str] = Graph()
        graph.add_vertex("A")
        assert not has_undirected_cycle(graph)

    def test_none_is_a_valid_vertex(self) -> None:
        graph: Graph[str | None] = Graph()
        graph.add_edge(None, "A")
        graph.add_edge("A", "B")
        graph.add_edge("B", None)
        assert has_undirected_cycle(graph)

    def test_rejects_directed_graph(self) -> None:
        with pytest.raises(ValueError, match="undirected graph"):
            has_undirected_cycle(Graph(directed=True))


class TestDirectedCycleDetection:
    def test_acyclic_directed_graph(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")
        graph.add_edge("C", "D")
        assert not has_directed_cycle(graph)
        assert not has_cycle(graph)

    def test_detects_directed_cycle(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        graph.add_edge("C", "A")
        assert has_directed_cycle(graph)
        assert has_cycle(graph)

    def test_detects_self_loop(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_edge("A", "A")
        assert has_directed_cycle(graph)

    def test_checks_disconnected_components(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_edge("A", "B")
        graph.add_vertex("isolated")
        graph.add_edge("X", "Y")
        graph.add_edge("Y", "Z")
        graph.add_edge("Z", "X")
        assert has_directed_cycle(graph)

    def test_acyclic_disconnected_components(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_edge("A", "B")
        graph.add_edge("X", "Y")
        graph.add_vertex("isolated")
        assert not has_directed_cycle(graph)

    def test_cross_edge_to_completed_vertex_is_not_a_cycle(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("C", "B")
        assert not has_directed_cycle(graph)

    def test_empty_graph(self) -> None:
        assert not has_directed_cycle(Graph(directed=True))

    def test_single_vertex_without_loop(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_vertex("A")
        assert not has_directed_cycle(graph)

    def test_rejects_undirected_graph(self) -> None:
        with pytest.raises(ValueError, match="directed graph"):
            has_directed_cycle(Graph())
