"""Array-backed binary heap and priority queue."""

from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Generic, TypeVar

from dsa._typing import SupportsOrdering

T = TypeVar("T", bound=SupportsOrdering)


class BinaryHeap(Generic[T]):
    """A min-heap by default; set min_heap=False for a max-heap."""

    def __init__(self, values: Iterable[T] = (), *, min_heap: bool = True) -> None:
        self._data = list(values)
        self._min_heap = min_heap
        for index in range(len(self._data) // 2 - 1, -1, -1):
            self._sift_down(index)

    def _higher_priority(self, first: T, second: T) -> bool:
        return first < second if self._min_heap else first > second

    def _sift_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2
            if not self._higher_priority(self._data[index], self._data[parent]):
                break
            self._data[index], self._data[parent] = (
                self._data[parent], self._data[index]
            )
            index = parent

    def _sift_down(self, index: int) -> None:
        size = len(self._data)
        while True:
            left = 2 * index + 1
            right = left + 1
            best = index
            if left < size and self._higher_priority(
                self._data[left], self._data[best]
            ):
                best = left
            if right < size and self._higher_priority(
                self._data[right], self._data[best]
            ):
                best = right
            if best == index:
                return
            self._data[index], self._data[best] = self._data[best], self._data[index]
            index = best

    def push(self, value: T) -> None:
        self._data.append(value)
        self._sift_up(len(self._data) - 1)

    def peek(self) -> T:
        if not self._data:
            raise IndexError("peek from an empty heap")
        return self._data[0]

    def pop(self) -> T:
        if not self._data:
            raise IndexError("pop from an empty heap")
        if len(self._data) == 1:
            return self._data.pop()
        result = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)
        return result

    def is_empty(self) -> bool:
        return not self._data

    def clear(self) -> None:
        self._data.clear()

    def __len__(self) -> int:
        return len(self._data)

    def __bool__(self) -> bool:
        return bool(self._data)

    def __iter__(self) -> Iterator[T]:
        """Iterate over heap storage order, not sorted order."""
        return iter(self._data.copy())


class PriorityQueue(Generic[T]):
    """A min-priority queue backed by BinaryHeap."""

    def __init__(self, values: Iterable[T] = ()) -> None:
        self._heap: BinaryHeap[T] = BinaryHeap(values)

    def enqueue(self, value: T) -> None:
        self._heap.push(value)

    def dequeue(self) -> T:
        return self._heap.pop()

    def peek(self) -> T:
        return self._heap.peek()

    def is_empty(self) -> bool:
        return self._heap.is_empty()

    def __len__(self) -> int:
        return len(self._heap)

    def __bool__(self) -> bool:
        return bool(self._heap)
