"""DFS-based cycle detection for directed and undirected graphs."""

from __future__ import annotations

from collections.abc import Hashable, Iterator
from typing import TypeVar

from dsa.graphs.graph import Graph

V = TypeVar("V", bound=Hashable)


def has_directed_cycle(graph: Graph[V]) -> bool:
    """Detect directed cycles using iterative DFS and active-path back edges.

    Checks every component. Time: O(V + E). Auxiliary space: O(V).
    """
    if not graph.directed:
        raise ValueError("has_directed_cycle requires a directed graph")

    # 1 = active (on the DFS path), 2 = complete; absent = unseen.
    state: dict[V, int] = {}
    for start in graph.vertices():
        if start in state:
            continue
        state[start] = 1
        stack: list[tuple[V, Iterator[V]]] = [(start, iter(graph.neighbors(start)))]
        while stack:
            vertex, neighbors = stack[-1]
            try:
                neighbor = next(neighbors)
            except StopIteration:
                state[vertex] = 2
                stack.pop()
                continue
            neighbor_state = state.get(neighbor, 0)
            if neighbor_state == 1:
                return True
            if neighbor_state == 0:
                state[neighbor] = 1
                stack.append((neighbor, iter(graph.neighbors(neighbor))))
    return False


def has_undirected_cycle(graph: Graph[V]) -> bool:
    """Detect undirected cycles using DFS and parent tracking.

    Checks every component and detects self-loops. Time: O(V + E).
    Auxiliary space: O(V).
    """
    if graph.directed:
        raise ValueError("has_undirected_cycle requires an undirected graph")

    visited: set[V] = set()
    parent: dict[V, V] = {}
    for start in graph.vertices():
        if start in visited:
            continue
        visited.add(start)
        stack = [start]
        while stack:
            vertex = stack.pop()
            for neighbor in graph.neighbors(vertex):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = vertex
                    stack.append(neighbor)
                elif vertex not in parent or neighbor != parent[vertex]:
                    return True
    return False


def has_cycle(graph: Graph[V]) -> bool:
    """Detect a cycle, selecting the DFS strategy from graph direction.

    Time: O(V + E). Auxiliary space: O(V).
    """
    if graph.directed:
        return has_directed_cycle(graph)
    return has_undirected_cycle(graph)
