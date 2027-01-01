"""A first-in, first-out (FIFO) queue."""

from __future__ import annotations

from collections.abc import Iterator
from typing import Generic, TypeVar

T = TypeVar("T")


class _Node(Generic[T]):
    __slots__ = ("value", "next")

    def __init__(self, value: T) -> None:
        self.value = value
        self.next: _Node[T] | None = None


class Queue(Generic[T]):
    """A FIFO queue backed by singly linked nodes.

    Enqueue and dequeue are both O(1). Iteration runs front to rear.
    """

    def __init__(self) -> None:
        self._front: _Node[T] | None = None
        self._rear: _Node[T] | None = None
        self._size = 0

    def enqueue(self, item: T) -> None:
        """Add an item to the rear of the queue."""
        node = _Node(item)
        if self._rear is None:
            self._front = self._rear = node
        else:
            self._rear.next = node
            self._rear = node
        self._size += 1

    def dequeue(self) -> T:
        """Remove and return the front item.

        Raises:
            IndexError: If the queue is empty.
        """
        if self._front is None:
            raise IndexError("dequeue from empty queue")
        node = self._front
        self._front = node.next
        self._size -= 1
        if self._front is None:
            self._rear = None
        return node.value

    def peek(self) -> T:
        """Return the front item without removing it."""
        if self._front is None:
            raise IndexError("peek from empty queue")
        return self._front.value

    def is_empty(self) -> bool:
        return self._size == 0

    def size(self) -> int:
        return self._size

    def clear(self) -> None:
        self._front = None
        self._rear = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __bool__(self) -> bool:
        return not self.is_empty()

    def __iter__(self) -> Iterator[T]:
        current = self._front
        while current is not None:
            yield current.value
            current = current.next

    def __repr__(self) -> str:
        return f"Queue({list(self)!r})"
