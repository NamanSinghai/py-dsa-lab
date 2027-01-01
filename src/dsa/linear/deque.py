"""A double-ended queue backed by a doubly linked list."""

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


class Deque(Generic[T]):
    """A double-ended queue with O(1) insertion and removal at both ends."""

    def __init__(self, values: Iterable[T] | None = None) -> None:
        self._front: _Node[T] | None = None
        self._rear: _Node[T] | None = None
        self._size = 0
        if values is not None:
            for value in values:
                self.append(value)

    def append(self, value: T) -> None:
        """Add a value to the rear."""
        node = _Node(value)
        node.prev = self._rear
        if self._rear is None:
            self._front = node
        else:
            self._rear.next = node
        self._rear = node
        self._size += 1

    def appendleft(self, value: T) -> None:
        """Add a value to the front."""
        node = _Node(value)
        node.next = self._front
        if self._front is None:
            self._rear = node
        else:
            self._front.prev = node
        self._front = node
        self._size += 1

    def pop(self) -> T:
        """Remove and return the rear value."""
        if self._rear is None:
            raise IndexError("pop from an empty deque")
        node = self._rear
        self._rear = node.prev
        if self._rear is None:
            self._front = None
        else:
            self._rear.next = None
        self._size -= 1
        return node.value

    def popleft(self) -> T:
        """Remove and return the front value."""
        if self._front is None:
            raise IndexError("pop from an empty deque")
        node = self._front
        self._front = node.next
        if self._front is None:
            self._rear = None
        else:
            self._front.prev = None
        self._size -= 1
        return node.value

    def peek(self) -> T:
        """Return the rear value without removing it."""
        if self._rear is None:
            raise IndexError("peek from an empty deque")
        return self._rear.value

    def peekleft(self) -> T:
        """Return the front value without removing it."""
        if self._front is None:
            raise IndexError("peek from an empty deque")
        return self._front.value

    def clear(self) -> None:
        """Remove all values."""
        self._front = None
        self._rear = None
        self._size = 0

    def is_empty(self) -> bool:
        return self._size == 0

    def size(self) -> int:
        return self._size

    def __len__(self) -> int:
        return self._size

    def __bool__(self) -> bool:
        return not self.is_empty()

    def __iter__(self) -> Iterator[T]:
        current = self._front
        while current is not None:
            yield current.value
            current = current.next

    def __reversed__(self) -> Iterator[T]:
        current = self._rear
        while current is not None:
            yield current.value
            current = current.prev

    def __repr__(self) -> str:
        return f"Deque({list(self)!r})"
