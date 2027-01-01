"""A generic singly linked list."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

T = TypeVar("T")


class _Node(Generic[T]):
    __slots__ = ("value", "next")

    def __init__(self, value: T) -> None:
        self.value = value
        self.next: _Node[T] | None = None


class LinkedList(Generic[T]):
    """A singly linked list with head and tail references.

    Append and prepend are O(1). Indexed access, insertion, removal, and
    search are O(n). Reversal is O(n) time and O(1) auxiliary space.
    """

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._head: _Node[T] | None = None
        self._tail: _Node[T] | None = None
        self._size = 0
        if values is not None:
            for value in values:
                self.append(value)

    def append(self, value: T) -> None:
        """Add a value to the end of the list."""
        node = _Node(value)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def prepend(self, value: T) -> None:
        """Add a value to the beginning of the list."""
        node = _Node(value)
        node.next = self._head
        self._head = node
        if self._tail is None:
            self._tail = node
        self._size += 1

    def insert(self, index: int, value: T) -> None:
        """Insert value before index; index may equal len(self)."""
        if index < 0 or index > self._size:
            raise IndexError("linked list insertion index out of range")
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
            raise IndexError("linked list removal index out of range")
        if index == 0:
            assert self._head is not None
            removed = self._head
            self._head = removed.next
            self._size -= 1
            if self._head is None:
                self._tail = None
            return removed.value

        previous = self._node_at(index - 1)
        candidate = previous.next
        assert candidate is not None
        previous.next = candidate.next
        self._size -= 1
        if candidate is self._tail:
            self._tail = previous
        return candidate.value

    def find(self, value: T) -> int:
        """Return the first index of value, or -1 when absent."""
        for index, item in enumerate(self):
            if item == value:
                return index
        return -1

    def reverse(self) -> None:
        """Reverse the list in place."""
        previous: _Node[T] | None = None
        current = self._head
        self._tail = self._head
        while current is not None:
            following = current.next
            current.next = previous
            previous = current
            current = following
        self._head = previous

    def clear(self) -> None:
        self._head = None
        self._tail = None
        self._size = 0

    def is_empty(self) -> bool:
        return self._size == 0

    def size(self) -> int:
        return self._size

    def _node_at(self, index: int) -> _Node[T]:
        if index < 0 or index >= self._size:
            raise IndexError("linked list index out of range")
        current: _Node[T] | None = self._head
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
        while current is not None:
            yield current.value
            current = current.next

    def __repr__(self) -> str:
        return f"LinkedList({list(self)!r})"
