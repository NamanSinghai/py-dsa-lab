"""A self-balancing AVL search tree."""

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
    height: int = 1


class AVLTree(Generic[T]):
    """An AVL tree that ignores duplicates and maintains logarithmic height."""

    def __init__(self, values: Iterable[T] = ()) -> None:
        self._root: _Node[T] | None = None
        self._size = 0
        for value in values:
            self.insert(value)

    @staticmethod
    def _height(node: _Node[T] | None) -> int:
        return node.height if node is not None else 0

    @classmethod
    def _refresh(cls, node: _Node[T]) -> None:
        node.height = 1 + max(cls._height(node.left), cls._height(node.right))

    @classmethod
    def _balance(cls, node: _Node[T]) -> int:
        return cls._height(node.left) - cls._height(node.right)

    @classmethod
    def _rotate_right(cls, root: _Node[T]) -> _Node[T]:
        pivot = root.left
        if pivot is None:
            return root
        root.left = pivot.right
        pivot.right = root
        cls._refresh(root)
        cls._refresh(pivot)
        return pivot

    @classmethod
    def _rotate_left(cls, root: _Node[T]) -> _Node[T]:
        pivot = root.right
        if pivot is None:
            return root
        root.right = pivot.left
        pivot.left = root
        cls._refresh(root)
        cls._refresh(pivot)
        return pivot

    @classmethod
    def _rebalance(cls, node: _Node[T]) -> _Node[T]:
        cls._refresh(node)
        balance = cls._balance(node)
        if balance > 1:
            if node.left is not None and cls._balance(node.left) < 0:
                node.left = cls._rotate_left(node.left)
            return cls._rotate_right(node)
        if balance < -1:
            if node.right is not None and cls._balance(node.right) > 0:
                node.right = cls._rotate_right(node.right)
            return cls._rotate_left(node)
        return node

    def insert(self, value: T) -> bool:
        """Insert value; return False if duplicate."""
        self._root, inserted = self._insert(self._root, value)
        if inserted:
            self._size += 1
        return inserted

    def _insert(self, node: _Node[T] | None, value: T) -> tuple[_Node[T], bool]:
        if node is None:
            return _Node(value), True
        if value == node.value:
            return node, False
        if value < node.value:
            node.left, inserted = self._insert(node.left, value)
        else:
            node.right, inserted = self._insert(node.right, value)
        return (self._rebalance(node), True) if inserted else (node, False)

    def search(self, value: T) -> bool:
        node = self._root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def delete(self, value: T) -> bool:
        """Delete value if present and restore AVL balance."""
        self._root, removed = self._delete(self._root, value)
        if removed:
            self._size -= 1
        return removed

    def _delete(self, node: _Node[T] | None, value: T) -> tuple[_Node[T] | None, bool]:
        if node is None:
            return None, False
        if value < node.value:
            node.left, removed = self._delete(node.left, value)
        elif value > node.value:
            node.right, removed = self._delete(node.right, value)
        else:
            if node.left is None:
                return node.right, True
            if node.right is None:
                return node.left, True
            successor = node.right
            while successor.left is not None:
                successor = successor.left
            node.value = successor.value
            node.right, _ = self._delete(node.right, successor.value)
            removed = True
        return (self._rebalance(node), True) if removed else (node, False)

    def inorder(self) -> list[T]:
        result: list[T] = []

        def visit(node: _Node[T] | None) -> None:
            if node is not None:
                visit(node.left)
                result.append(node.value)
                visit(node.right)

        visit(self._root)
        return result

    @property
    def height(self) -> int:
        """Return tree height; an empty tree has height zero."""
        return self._height(self._root)

    def __iter__(self) -> Iterator[T]:
        return iter(self.inorder())

    def __len__(self) -> int:
        return self._size

    def __bool__(self) -> bool:
        return self._size > 0
