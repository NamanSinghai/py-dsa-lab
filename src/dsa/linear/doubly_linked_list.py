"""A generic doubly linked list."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

T = TypeVar("T")


class _Node(Generic[T]):
    __slots__ = ("value", "prev", "next")

    def __init__(self, value: T) -> None:
        self.value = value
        self.prev: _Node[T] | None = None
        self.next: _Node[T] | None = None


class DoublyLinkedList(Generic[T]):
    """A doubly linked list with head and tail references.

    Append, prepend, and removal at either end are O(1). Indexed access,
    insertion, removal by index, and search are O(n). Reversal is O(n)
    time and O(1) auxiliary space.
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
        node.prev = self._tail
        if self._tail is None:
            self._head = node
        else:
            self._tail.next = node
        self._tail = node
        self._size += 1

    def prepend(self, value: T) -> None:
        """Add a value to the beginning of the list."""
        node = _Node(value)
        node.next = self._head
        if self._head is None:
            self._tail = node
        else:
            self._head.prev = node
        self._head = node
        self._size += 1

    def insert(self, index: int, value: T) -> None:
        """Insert value before index; index may equal len(self)."""
        if index < 0 or index > self._size:
            raise IndexError("doubly linked list insertion index out of range")
        if index == 0:
            self.prepend(value)
            return
        if index == self._size:
            self.append(value)
            return
        following = self._node_at(index)
        previous = following.prev
        node = _Node(value)
        node.prev = previous
        node.next = following
        following.prev = node
        if previous is not None:
            previous.next = node
        self._size += 1

    def get(self, index: int) -> T:
        """Return the value at index."""
        return self._node_at(index).value

    def remove(self, index: int) -> T:
        """Remove and return the value at index."""
        node = self._node_at(index)
        previous = node.prev
        following = node.next
        if previous is None:
            self._head = following
        else:
            previous.next = following
        if following is None:
            self._tail = previous
        else:
            following.prev = previous
        self._size -= 1
        return node.value

    def find(self, value: T) -> int:
        """Return the first index of value, or -1 when absent."""
        for index, item in enumerate(self):
            if item == value:
                return index
        return -1

    def reverse(self) -> None:
        """Reverse the list in place."""
        current = self._head
        while current is not None:
            current.prev, current.next = current.next, current.prev
            current = current.prev
        self._head, self._tail = self._tail, self._head

    def clear(self) -> None:
        """Remove all values from the list."""
        self._head = None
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
            raise IndexError("doubly linked list index out of range")
        if index < self._size // 2:
            current = self._head
            for _ in range(index):
                assert current is not None
                current = current.next
        else:
            current = self._tail
            for _ in range(self._size - index - 1):
                assert current is not None
                current = current.prev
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

    def __reversed__(self) -> Iterator[T]:
        current = self._tail
        while current is not None:
            yield current.value
            current = current.prev

    def __repr__(self) -> str:
        return f"DoublyLinkedList({list(self)!r})"
