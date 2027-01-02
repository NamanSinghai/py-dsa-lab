"""Adjacency-list graph for directed, undirected, weighted, and unweighted graphs."""

from __future__ import annotations

import math
from collections import deque
from collections.abc import Hashable, Iterator
from numbers import Real
from typing import Generic, TypeVar

V = TypeVar("V", bound=Hashable)


class Graph(Generic[V]):
    """A simple graph backed by insertion-ordered adjacency dictionaries.

    Vertices are added automatically when an edge is added. Parallel edges are
    not supported: adding an existing edge updates its weight. Self-loops are
    supported. Traversals visit only vertices reachable from the start vertex.

    For an undirected graph, each edge is stored in both endpoint adjacency
    maps. In an unweighted graph every edge has an implicit weight of 1.
    """

    def __init__(self, *, directed: bool = False, weighted: bool = False) -> None:
        self._directed = directed
        self._weighted = weighted
        self._adjacency: dict[V, dict[V, int | float]] = {}

    @property
    def directed(self) -> bool:
        """Whether edges have a direction."""
        return self._directed

    @property
    def weighted(self) -> bool:
        """Whether edges require explicit numeric weights."""
        return self._weighted

    def add_vertex(self, vertex: V) -> bool:
        """Add a vertex; return False if it already exists. O(1) average."""
        if vertex in self._adjacency:
            return False
        self._adjacency[vertex] = {}
        return True

    def add_edge(
        self, source: V, destination: V, weight: int | float | None = None
    ) -> None:
        """Add or update an edge, automatically adding missing endpoints.

        Weighted graphs require a finite numeric weight. Unweighted graphs
        reject an explicit weight. Adding an existing edge replaces its weight.
        """
        if self._weighted:
            if (
                weight is None
                or isinstance(weight, bool)
                or not isinstance(weight, Real)
                or not math.isfinite(weight)
            ):
                raise ValueError("weighted graphs require a finite numeric weight")
            edge_weight: int | float = weight
        else:
            if weight is not None:
                raise ValueError("cannot supply a weight to an unweighted graph")
            edge_weight = 1

        self.add_vertex(source)
        self.add_vertex(destination)
        self._adjacency[source][destination] = edge_weight
        if not self._directed:
            self._adjacency[destination][source] = edge_weight

    def remove_vertex(self, vertex: V) -> bool:
        """Remove a vertex and all incident edges; return whether it existed."""
        if vertex not in self._adjacency:
            return False
        del self._adjacency[vertex]
        for neighbors in self._adjacency.values():
            neighbors.pop(vertex, None)
        return True

    def remove_edge(self, source: V, destination: V) -> bool:
        """Remove an edge; raise KeyError if either endpoint is absent."""
        self._require_vertex(source)
        self._require_vertex(destination)
        if destination not in self._adjacency[source]:
            return False
        del self._adjacency[source][destination]
        if not self._directed:
            del self._adjacency[destination][source]
        return True

    def has_edge(self, source: V, destination: V) -> bool:
        """Return whether the edge exists; missing vertices raise KeyError."""
        self._require_vertex(source)
        self._require_vertex(destination)
        return destination in self._adjacency[source]

    def get_edge_weight(self, source: V, destination: V) -> int | float:
        """Return an edge's weight (1 for unweighted edges).

        Raise KeyError if an endpoint or the edge is absent.
        """
        self._require_vertex(source)
        self._require_vertex(destination)
        try:
            return self._adjacency[source][destination]
        except KeyError:
            message = f"edge {source!r} -> {destination!r} does not exist"
            raise KeyError(message) from None

    def neighbors(self, vertex: V) -> list[V]:
        """Return adjacent vertices in insertion order. O(degree(vertex))."""
        self._require_vertex(vertex)
        return list(self._adjacency[vertex])

    def vertices(self) -> list[V]:
        """Return all vertices in insertion order. O(V)."""
        return list(self._adjacency)

    def edges(self) -> list[tuple[V, V]]:
        """Return edges in insertion order, listing undirected edges once."""
        result: list[tuple[V, V]] = []
        seen: set[frozenset[V]] = set()
        for source, adjacent in self._adjacency.items():
            for destination in adjacent:
                if self._directed:
                    result.append((source, destination))
                    continue
                key = frozenset((source, destination))
                if key not in seen:
                    seen.add(key)
                    result.append((source, destination))
        return result

    def bfs(self, start: V) -> list[V]:
        """Return breadth-first traversal from start. O(V + E) time."""
        self._require_vertex(start)
        visited = {start}
        result: list[V] = []
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            for neighbor in self._adjacency[vertex]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return result

    def dfs(self, start: V) -> list[V]:
        """Return depth-first traversal from start. O(V + E) time.

        Neighbors are visited in their insertion order.
        """
        self._require_vertex(start)
        visited: set[V] = set()
        result: list[V] = []
        stack = [start]
        while stack:
            vertex = stack.pop()
            if vertex in visited:
                continue
            visited.add(vertex)
            result.append(vertex)
            for neighbor in reversed(self._adjacency[vertex]):
                if neighbor not in visited:
                    stack.append(neighbor)
        return result

    def has_path(self, source: V, destination: V) -> bool:
        """Return whether destination is reachable from source. O(V + E)."""
        self._require_vertex(source)
        self._require_vertex(destination)
        if source == destination:
            return True
        visited = {source}
        queue = deque([source])
        while queue:
            vertex = queue.popleft()
            for neighbor in self._adjacency[vertex]:
                if neighbor == destination:
                    return True
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return False

    def _require_vertex(self, vertex: V) -> None:
        if vertex not in self._adjacency:
            raise KeyError(f"vertex {vertex!r} does not exist")

    def __contains__(self, vertex: object) -> bool:
        return vertex in self._adjacency

    def __iter__(self) -> Iterator[V]:
        """Iterate over vertices in insertion order."""
        return iter(self._adjacency)

    def __len__(self) -> int:
        return len(self._adjacency)

    def __bool__(self) -> bool:
        return bool(self._adjacency)
