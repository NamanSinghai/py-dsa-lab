"""A FIFO queue backed by a dynamically resizing circular array."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar, cast

T = TypeVar("T")


class CircularArrayQueue(Generic[T]):
    """A dynamically resizing ring-buffer queue.

    Enqueue and dequeue are amortized O(1); peek is O(1). Iteration is
    front-to-rear. The backing array grows when full and never shrinks.
    """

    def __init__(
        self, values: Iterable[T] | None = None, initial_capacity: int = 8
    ) -> None:
        if initial_capacity < 1:
            raise ValueError("initial_capacity must be at least 1")
        self._items: list[T | None] = [None] * initial_capacity
        self._front = 0
        self._size = 0
        if values is not None:
            for value in values:
                self.enqueue(value)

    @property
    def capacity(self) -> int:
        """Return the current backing-array capacity."""
        return len(self._items)

    def enqueue(self, item: T) -> None:
        """Add an item to the rear, growing the buffer when necessary."""
        if self._size == self.capacity:
            self._resize(self.capacity * 2)
        rear = (self._front + self._size) % self.capacity
        self._items[rear] = item
        self._size += 1

    def dequeue(self) -> T:
        """Remove and return the front item."""
        if self._size == 0:
            raise IndexError("dequeue from empty queue")
        item = cast(T, self._items[self._front])
        self._items[self._front] = None
        self._front = (self._front + 1) % self.capacity
        self._size -= 1
        if self._size == 0:
            self._front = 0
        return item

    def peek(self) -> T:
        """Return the front item without removing it."""
        if self._size == 0:
            raise IndexError("peek from empty queue")
        return cast(T, self._items[self._front])

    def clear(self) -> None:
        """Remove all items while retaining the current capacity."""
        self._items = [None] * self.capacity
        self._front = 0
        self._size = 0

    def _resize(self, new_capacity: int) -> None:
        items: list[T | None] = [None] * new_capacity
        for index, value in enumerate(self):
            items[index] = value
        self._items = items
        self._front = 0

    def is_empty(self) -> bool:
        return self._size == 0

    def size(self) -> int:
        return self._size

    def __len__(self) -> int:
        return self._size

    def __bool__(self) -> bool:
        return not self.is_empty()

    def __iter__(self) -> Iterator[T]:
        for offset in range(self._size):
            index = (self._front + offset) % self.capacity
            yield cast(T, self._items[index])

    def __repr__(self) -> str:
        return f"CircularArrayQueue({list(self)!r})"
