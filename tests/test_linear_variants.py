"""Tests for deque and circular-array queue."""

import pytest

from dsa.linear import CircularArrayQueue, Deque


class TestDeque:
    def test_operations_at_both_ends(self) -> None:
        items: Deque[int] = Deque([2, 3])
        items.appendleft(1)
        items.append(4)
        assert list(items) == [1, 2, 3, 4]
        assert list(reversed(items)) == [4, 3, 2, 1]
        assert items.peekleft() == 1
        assert items.peek() == 4
        assert items.popleft() == 1
        assert items.pop() == 4
        assert list(items) == [2, 3]

    def test_empty_errors_and_reuse(self) -> None:
        items: Deque[int] = Deque()
        with pytest.raises(IndexError):
            items.pop()
        with pytest.raises(IndexError):
            items.popleft()
        with pytest.raises(IndexError):
            items.peek()
        with pytest.raises(IndexError):
            items.peekleft()
        items.append(10)
        assert items.pop() == 10
        items.appendleft(20)
        assert items.popleft() == 20
        assert not items

    def test_clear(self) -> None:
        items: Deque[int] = Deque([1, 2, 3])
        items.clear()
        assert len(items) == 0
        assert list(items) == []


class TestCircularArrayQueue:
    def test_fifo_and_wraparound(self) -> None:
        queue: CircularArrayQueue[int] = CircularArrayQueue(initial_capacity=3)
        queue.enqueue(1)
        queue.enqueue(2)
        queue.enqueue(3)
        assert queue.dequeue() == 1
        assert queue.dequeue() == 2
        queue.enqueue(4)
        queue.enqueue(5)
        assert list(queue) == [3, 4, 5]
        assert [queue.dequeue(), queue.dequeue(), queue.dequeue()] == [3, 4, 5]
        assert queue.is_empty()

    def test_grows_when_full(self) -> None:
        queue: CircularArrayQueue[int] = CircularArrayQueue(initial_capacity=2)
        for value in range(10):
            queue.enqueue(value)
        assert queue.capacity >= 10
        assert list(queue) == list(range(10))

    def test_constructor_peek_and_errors(self) -> None:
        queue: CircularArrayQueue[str] = CircularArrayQueue(["a", "b"], 1)
        assert queue.peek() == "a"
        assert queue.dequeue() == "a"
        assert queue.dequeue() == "b"
        with pytest.raises(IndexError):
            queue.dequeue()
        with pytest.raises(IndexError):
            queue.peek()

    def test_invalid_capacity_and_clear(self) -> None:
        with pytest.raises(ValueError):
            CircularArrayQueue[int](initial_capacity=0)
        queue: CircularArrayQueue[int] = CircularArrayQueue([1, 2])
        capacity = queue.capacity
        queue.clear()
        assert queue.capacity == capacity
        assert not queue
