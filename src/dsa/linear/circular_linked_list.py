"""A generic circular singly linked list."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

T = TypeVar("T")


class _Node(Generic[T]):
    __slots__ = ("value", "next")

    def __init__(self, value: T) -> None:
        self.value = value
        self.next: _Node[T] | None = None


class CircularLinkedList(Generic[T]):
    """A circular singly linked list represented by a tail reference.

    Append and prepend are O(1). Indexed access, insertion, removal, and
    search are O(n). Reversal is O(n) time and O(1) auxiliary space.
    Iteration visits exactly the stored number of nodes.
    """

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._tail: _Node[T] | None = None
        self._size = 0
        if values is not None:
            for value in values:
                self.append(value)

    @property
    def _head(self) -> _Node[T] | None:
        """Return the first node, derived from the tail reference."""
        if self._tail is None:
            return None
        return self._tail.next

    def append(self, value: T) -> None:
        """Add a value to the end of the circular list."""
        node = _Node(value)
        if self._tail is None:
            node.next = node
        else:
            node.next = self._tail.next
            self._tail.next = node
        self._tail = node
        self._size += 1

    def prepend(self, value: T) -> None:
        """Add a value to the beginning of the circular list."""
        node = _Node(value)
        if self._tail is None:
            node.next = node
            self._tail = node
        else:
            node.next = self._tail.next
            self._tail.next = node
        self._size += 1

    def insert(self, index: int, value: T) -> None:
        """Insert value before index; index may equal len(self)."""
        if index < 0 or index > self._size:
            raise IndexError("circular linked list insertion index out of range")
        if index == 0:
            self.prepend(value)
            return
        if index == self._size:
            self.append(value)
            return
        previous = self._node_at(index - 1)
        node = _Node(value)
        node.next = previous.next
        previous.next = node
        self._size += 1

    def get(self, index: int) -> T:
        """Return the value at index."""
        return self._node_at(index).value

    def remove(self, index: int) -> T:
        """Remove and return the value at index."""
        if index < 0 or index >= self._size:
            raise IndexError("circular linked list removal index out of range")
        if self._size == 1:
            assert self._tail is not None
            removed = self._tail
            self._tail = None
            self._size = 0
            return removed.value
        if index == 0:
            assert self._tail is not None
            head = self._tail.next
            assert head is not None
            self._tail.next = head.next
            self._size -= 1
            return head.value
        previous = self._node_at(index - 1)
        candidate = previous.next
        assert candidate is not None
        previous.next = candidate.next
        if candidate is self._tail:
            self._tail = previous
        self._size -= 1
        return candidate.value

    def find(self, value: T) -> int:
        """Return the first index of value, or -1 when absent."""
        for index, item in enumerate(self):
            if item == value:
                return index
        return -1

    def reverse(self) -> None:
        """Reverse the circular list in place."""
        if self._size < 2:
            return
        old_head = self._head
        previous = self._tail
        current = old_head
        for _ in range(self._size):
            assert current is not None
            following = current.next
            current.next = previous
            previous = current
            current = following
        self._tail = old_head

    def clear(self) -> None:
        """Remove all values from the circular list."""
        self._tail = None
        self._size = 0

    def is_empty(self) -> bool:
        """Return whether the list contains no values."""
        return self._size == 0

    def size(self) -> int:
        """Return the number of values in the list."""
        return self._size

    def _node_at(self, index: int) -> _Node[T]:
        if index < 0 or index >= self._size:
            raise IndexError("circular linked list index out of range")
        current = self._head
        for _ in range(index):
            assert current is not None
            current = current.next
        assert current is not None
        return current

    def __len__(self) -> int:
        return self._size

    def __bool__(self) -> bool:
        return not self.is_empty()

    def __iter__(self) -> Iterator[T]:
        current = self._head
        for _ in range(self._size):
            assert current is not None
            yield current.value
            current = current.next

    def __repr__(self) -> str:
        return f"CircularLinkedList({list(self)!r})"
