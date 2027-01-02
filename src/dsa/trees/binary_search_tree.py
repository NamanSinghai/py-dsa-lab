"""A node-based binary search tree."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from typing import Generic, TypeVar

from dsa._typing import SupportsOrdering

T = TypeVar("T", bound=SupportsOrdering)


@dataclass
class _Node(Generic[T]):
    value: T
    left: _Node[T] | None = None
    right: _Node[T] | None = None


class BinarySearchTree(Generic[T]):
    """A BST that ignores duplicates; inorder iteration is sorted."""

    def __init__(self, values: Iterable[T] = ()) -> None:
        self._root: _Node[T] | None = None
        self._size = 0
        for value in values:
            self.insert(value)

    def insert(self, value: T) -> bool:
        """Insert value; return False if already present."""
        if self._root is None:
            self._root = _Node(value)
            self._size = 1
            return True
        node = self._root
        while True:
            if value == node.value:
                return False
            if value < node.value:
                if node.left is None:
                    node.left = _Node(value)
                    self._size += 1
                    return True
                node = node.left
            else:
                if node.right is None:
                    node.right = _Node(value)
                    self._size += 1
                    return True
                node = node.right

    def search(self, value: T) -> bool:
        """Return whether value exists."""
        node = self._root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def minimum(self) -> T:
        """Return the smallest value; raise IndexError if empty."""
        if self._root is None:
            raise IndexError("minimum from an empty tree")
        node = self._root
        while node.left is not None:
            node = node.left
        return node.value

    def maximum(self) -> T:
        """Return the largest value; raise IndexError if empty."""
        if self._root is None:
            raise IndexError("maximum from an empty tree")
        node = self._root
        while node.right is not None:
            node = node.right
        return node.value

    def delete(self, value: T) -> bool:
        """Delete a value if present."""
        self._root, removed = self._delete(self._root, value)
        if removed:
            self._size -= 1
        return removed

    def _delete(self, node: _Node[T] | None, value: T) -> tuple[_Node[T] | None, bool]:
        if node is None:
            return None, False
        if value < node.value:
            node.left, removed = self._delete(node.left, value)
            return node, removed
        if value > node.value:
            node.right, removed = self._delete(node.right, value)
            return node, removed
        if node.left is None:
            return node.right, True
        if node.right is None:
            return node.left, True
        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.value = successor.value
        node.right, _ = self._delete(node.right, successor.value)
        return node, True

    def inorder(self) -> list[T]:
        """Return values in ascending order."""
        result: list[T] = []

        def visit(node: _Node[T] | None) -> None:
            if node is not None:
                visit(node.left)
                result.append(node.value)
                visit(node.right)

        visit(self._root)
        return result

    def __iter__(self) -> Iterator[T]:
        return iter(self.inorder())

    def __len__(self) -> int:
        return self._size

    def __bool__(self) -> bool:
        return self._size > 0
