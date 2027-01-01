"""Tests for stack, queue, and singly linked list."""

import pytest

from dsa.linear import LinkedList, Queue, Stack


class TestStack:
    def test_push_pop_lifo(self) -> None:
        stack: Stack[int] = Stack()
        stack.push(1)
        stack.push(2)
        stack.push(3)
        assert list(stack) == [3, 2, 1]
        assert [stack.pop(), stack.pop(), stack.pop()] == [3, 2, 1]
        assert stack.is_empty()

    def test_peek_does_not_remove(self) -> None:
        stack: Stack[str] = Stack()
        stack.push("a")
        assert stack.peek() == "a"
        assert len(stack) == 1

    @pytest.mark.parametrize("operation", ["pop", "peek"])
    def test_empty_operations_raise(self, operation: str) -> None:
        stack: Stack[int] = Stack()
        with pytest.raises(IndexError):
            getattr(stack, operation)()

    def test_clear_and_truthiness(self) -> None:
        stack: Stack[int] = Stack()
        stack.push(1)
        assert stack
        stack.clear()
        assert not stack
        assert len(stack) == 0


class TestQueue:
    def test_enqueue_dequeue_fifo(self) -> None:
        queue: Queue[int] = Queue()
        for value in (1, 2, 3):
            queue.enqueue(value)
        assert list(queue) == [1, 2, 3]
        assert [queue.dequeue(), queue.dequeue(), queue.dequeue()] == [1, 2, 3]
        assert queue.is_empty()

    def test_dequeue_last_then_enqueue_again(self) -> None:
        queue: Queue[int] = Queue()
        queue.enqueue(1)
        assert queue.dequeue() == 1
        queue.enqueue(2)
        assert queue.dequeue() == 2

    def test_peek_and_empty_errors(self) -> None:
        queue: Queue[int] = Queue()
        with pytest.raises(IndexError):
            queue.peek()
        with pytest.raises(IndexError):
            queue.dequeue()
        queue.enqueue(7)
        assert queue.peek() == 7
        assert len(queue) == 1

    def test_clear(self) -> None:
        queue: Queue[int] = Queue()
        queue.enqueue(1)
        queue.clear()
        assert not queue
        assert len(queue) == 0


class TestLinkedList:
    def test_construct_and_iterate(self) -> None:
        linked: LinkedList[int] = LinkedList([1, 2, 3])
        assert list(linked) == [1, 2, 3]
        assert len(linked) == 3

    def test_append_prepend_insert(self) -> None:
        linked: LinkedList[int] = LinkedList()
        linked.append(2)
        linked.prepend(1)
        linked.insert(2, 4)
        linked.insert(2, 3)
        assert list(linked) == [1, 2, 3, 4]

    def test_get_remove_and_tail_integrity(self) -> None:
        linked: LinkedList[int] = LinkedList([1, 2, 3])
        assert linked.get(1) == 2
        assert linked.remove(2) == 3
        linked.append(4)
        assert list(linked) == [1, 2, 4]
        assert linked.remove(0) == 1
        assert linked.remove(0) == 2
        assert linked.remove(0) == 4
        assert linked.is_empty()

    def test_find_reverse_and_append_after_reverse(self) -> None:
        linked: LinkedList[int] = LinkedList([1, 2, 3])
        assert linked.find(2) == 1
        assert linked.find(9) == -1
        linked.reverse()
        assert list(linked) == [3, 2, 1]
        linked.append(4)
        assert list(linked) == [3, 2, 1, 4]

    def test_bounds_errors(self) -> None:
        linked: LinkedList[int] = LinkedList([1])
        with pytest.raises(IndexError):
            linked.get(-1)
        with pytest.raises(IndexError):
            linked.get(1)
        with pytest.raises(IndexError):
            linked.insert(2, 3)
        with pytest.raises(IndexError):
            linked.remove(1)

    def test_clear(self) -> None:
        linked: LinkedList[int] = LinkedList([1, 2])
        linked.clear()
        assert not linked
        assert list(linked) == []
