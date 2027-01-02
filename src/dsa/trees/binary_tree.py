"""A general binary tree with depth-first and breadth-first traversals."""

from __future__ import annotations

from collections.abc import Iterator
from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass
class BinaryTreeNode(Generic[T]):
    """A node in a binary tree."""

    value: T
    left: BinaryTreeNode[T] | None = None
    right: BinaryTreeNode[T] | None = None


class BinaryTree(Generic[T]):
    """A binary tree whose shape is managed by assigning child nodes.

    Traversal methods return values in the named order. They do not mutate
    the tree. The tree deliberately does not prescribe an insertion policy.
    """

    def __init__(self, root: BinaryTreeNode[T] | None = None) -> None:
        self.root = root

    def preorder(self) -> list[T]:
        """Return values in root-left-right order. O(n) time and O(h) space."""
        result: list[T] = []

        def visit(node: BinaryTreeNode[T] | None) -> None:
            if node is None:
                return
            result.append(node.value)
            visit(node.left)
            visit(node.right)

        visit(self.root)
        return result

    def inorder(self) -> list[T]:
        """Return values in left-root-right order. O(n) time and O(h) space."""
        result: list[T] = []

        def visit(node: BinaryTreeNode[T] | None) -> None:
            if node is None:
                return
            visit(node.left)
            result.append(node.value)
            visit(node.right)

        visit(self.root)
        return result

    def postorder(self) -> list[T]:
        """Return values in left-right-root order. O(n) time and O(h) space."""
        result: list[T] = []

        def visit(node: BinaryTreeNode[T] | None) -> None:
            if node is None:
                return
            visit(node.left)
            visit(node.right)
            result.append(node.value)

        visit(self.root)
        return result

    def level_order(self) -> list[T]:
        """Return values level by level. O(n) time and O(w) space."""
        if self.root is None:
            return []
        result: list[T] = []
        queue = [self.root]
        index = 0
        while index < len(queue):
            node = queue[index]
            index += 1
            result.append(node.value)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        return result

    def __iter__(self) -> Iterator[T]:
        """Iterate in level-order."""
        return iter(self.level_order())

    def __len__(self) -> int:
        """Return the number of nodes. O(n) time."""
        return len(self.level_order())
