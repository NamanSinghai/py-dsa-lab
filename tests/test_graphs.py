"""Tests for adjacency-list graphs."""

import pytest

from dsa.graphs import Graph


class TestGraphBasics:
    def test_add_vertices_and_edges(self) -> None:
        graph: Graph[str] = Graph()
        assert graph.add_vertex("A")
        assert not graph.add_vertex("A")
        graph.add_edge("A", "B")
        assert graph.vertices() == ["A", "B"]
        assert graph.neighbors("A") == ["B"]
        assert graph.neighbors("B") == ["A"]
        assert graph.edges() == [("A", "B")]
        assert graph.has_edge("A", "B")
        assert graph.get_edge_weight("A", "B") == 1
        assert len(graph) == 2

    def test_undirected_edge_removal_and_vertex_removal(self) -> None:
        graph: Graph[str] = Graph()
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        assert graph.remove_edge("A", "B")
        assert not graph.has_edge("A", "B")
        assert not graph.remove_edge("A", "B")
        assert graph.remove_vertex("B")
        assert not graph.remove_vertex("missing")
        assert graph.vertices() == ["A", "C"]
        assert graph.neighbors("A") == []

    def test_self_loop_and_duplicate_edge_update(self) -> None:
        graph: Graph[str] = Graph(weighted=True)
        graph.add_edge("A", "A", 2.5)
        graph.add_edge("A", "A", 4)
        assert graph.edges() == [("A", "A")]
        assert graph.neighbors("A") == ["A"]
        assert graph.get_edge_weight("A", "A") == 4

    def test_missing_vertices_and_edges_raise_key_error(self) -> None:
        graph: Graph[str] = Graph()
        graph.add_vertex("A")
        with pytest.raises(KeyError):
            graph.neighbors("missing")
        with pytest.raises(KeyError):
            graph.has_edge("A", "missing")
        with pytest.raises(KeyError):
            graph.remove_edge("A", "missing")
        with pytest.raises(KeyError):
            graph.get_edge_weight("A", "A")


class TestDirectedGraph:
    def test_edges_are_one_way(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_edge("A", "B")
        assert graph.has_edge("A", "B")
        assert not graph.has_edge("B", "A")
        assert graph.edges() == [("A", "B")]

    def test_removing_vertex_removes_incoming_and_outgoing_edges(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_edge("A", "B")
        graph.add_edge("B", "C")
        assert graph.remove_vertex("B")
        assert graph.vertices() == ["A", "C"]
        assert graph.edges() == []


class TestWeightedGraph:
    def test_weighted_edges_and_updates(self) -> None:
        graph: Graph[str] = Graph(weighted=True)
        graph.add_edge("A", "B", 2.5)
        graph.add_edge("B", "C", 7)
        assert graph.get_edge_weight("A", "B") == 2.5
        assert graph.get_edge_weight("B", "A") == 2.5
        graph.add_edge("A", "B", 3)
        assert graph.get_edge_weight("A", "B") == 3

    @pytest.mark.parametrize("weight", [None, True, float("inf"), float("nan")])
    def test_invalid_weight_is_rejected(self, weight: int | float | None) -> None:
        graph: Graph[str] = Graph(weighted=True)
        with pytest.raises(ValueError):
            graph.add_edge("A", "B", weight)

    def test_unweighted_graph_rejects_explicit_weight(self) -> None:
        graph: Graph[str] = Graph()
        with pytest.raises(ValueError):
            graph.add_edge("A", "B", 2)


class TestGraphTraversal:
    def sample_graph(self) -> Graph[str]:
        graph: Graph[str] = Graph()
        graph.add_edge("A", "B")
        graph.add_edge("A", "C")
        graph.add_edge("B", "D")
        graph.add_edge("B", "E")
        graph.add_edge("C", "F")
        graph.add_vertex("isolated")
        return graph

    def test_breadth_first_search(self) -> None:
        graph = self.sample_graph()
        assert graph.bfs("A") == ["A", "B", "C", "D", "E", "F"]
        assert graph.bfs("isolated") == ["isolated"]

    def test_depth_first_search(self) -> None:
        graph = self.sample_graph()
        assert graph.dfs("A") == ["A", "B", "D", "E", "C", "F"]

    def test_path_existence(self) -> None:
        graph = self.sample_graph()
        assert graph.has_path("A", "F")
        assert graph.has_path("A", "A")
        assert graph.has_path("F", "A")
        assert not graph.has_path("A", "isolated")

    def test_path_existence_respects_edge_direction(self) -> None:
        graph: Graph[str] = Graph(directed=True)
        graph.add_edge("A", "B")
        assert graph.has_path("A", "B")
        assert not graph.has_path("B", "A")

    def test_traversals_reject_missing_start(self) -> None:
        graph: Graph[str] = Graph()
        with pytest.raises(KeyError):
            graph.bfs("missing")
        with pytest.raises(KeyError):
            graph.dfs("missing")
        with pytest.raises(KeyError):
            graph.has_path("missing", "also missing")
