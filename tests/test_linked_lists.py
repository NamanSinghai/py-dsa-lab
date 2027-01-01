"""Tests for doubly and circular linked lists."""

import pytest

from dsa.linear import CircularLinkedList, DoublyLinkedList


class TestDoublyLinkedList:
    def test_construct_and_iterate_both_directions(self) -> None:
        linked = DoublyLinkedList([1, 2, 3])
        assert list(linked) == [1, 2, 3]
        assert list(reversed(linked)) == [3, 2, 1]
        assert len(linked) == 3

    def test_insert_get_and_remove_boundaries(self) -> None:
        linked: DoublyLinkedList[int] = DoublyLinkedList()
        linked.append(2)
        linked.prepend(1)
        linked.insert(2, 4)
        linked.insert(2, 3)
        assert list(linked) == [1, 2, 3, 4]
        assert linked.get(2) == 3
        assert linked.remove(0) == 1
        assert linked.remove(2) == 4
        assert list(linked) == [2, 3]
        assert list(reversed(linked)) == [3, 2]

    def test_remove_until_empty_then_reuse(self) -> None:
        linked = DoublyLinkedList([1])
        assert linked.remove(0) == 1
        assert not linked
        linked.append(2)
        linked.prepend(1)
        assert list(linked) == [1, 2]

    def test_find_reverse_and_clear(self) -> None:
        linked = DoublyLinkedList([1, 2, 3])
        assert linked.find(2) == 1
        assert linked.find(9) == -1
        linked.reverse()
        assert list(linked) == [3, 2, 1]
        assert list(reversed(linked)) == [1, 2, 3]
        linked.clear()
        assert linked.is_empty()
        assert list(linked) == []

    @pytest.mark.parametrize("index", [-1, 1])
    def test_get_and_remove_bounds(self, index: int) -> None:
        linked = DoublyLinkedList([10])
        with pytest.raises(IndexError):
            linked.get(index)
        with pytest.raises(IndexError):
            linked.remove(index)

    def test_insert_bounds(self) -> None:
        linked = DoublyLinkedList([1])
        with pytest.raises(IndexError):
            linked.insert(2, 3)


class TestCircularLinkedList:
    def test_construct_and_iteration_is_bounded(self) -> None:
        linked = CircularLinkedList([1, 2, 3])
        assert list(linked) == [1, 2, 3]
        assert len(linked) == 3

    def test_append_prepend_insert_and_get(self) -> None:
        linked: CircularLinkedList[int] = CircularLinkedList()
        linked.append(2)
        linked.prepend(1)
        linked.insert(2, 4)
        linked.insert(2, 3)
        assert list(linked) == [1, 2, 3, 4]
        assert linked.get(3) == 4

    def test_remove_head_tail_and_only_node_then_reuse(self) -> None:
        linked = CircularLinkedList([1, 2, 3])
        assert linked.remove(0) == 1
        assert linked.remove(1) == 3
        assert list(linked) == [2]
        assert linked.remove(0) == 2
        assert linked.is_empty()
        linked.append(4)
        assert list(linked) == [4]

    def test_find_reverse_and_append_after_reverse(self) -> None:
        linked = CircularLinkedList([1, 2, 3])
        assert linked.find(2) == 1
        assert linked.find(9) == -1
        linked.reverse()
        assert list(linked) == [3, 2, 1]
        linked.append(4)
        assert list(linked) == [3, 2, 1, 4]

    def test_reverse_empty_and_singleton(self) -> None:
        linked: CircularLinkedList[int] = CircularLinkedList()
        linked.reverse()
        assert list(linked) == []
        linked.append(1)
        linked.reverse()
        assert list(linked) == [1]

    def test_clear(self) -> None:
        linked = CircularLinkedList([1, 2])
        linked.clear()
        assert not linked
        assert list(linked) == []

    @pytest.mark.parametrize("index", [-1, 1])
    def test_get_and_remove_bounds(self, index: int) -> None:
        linked = CircularLinkedList([10])
        with pytest.raises(IndexError):
            linked.get(index)
        with pytest.raises(IndexError):
            linked.remove(index)

    def test_insert_bounds(self) -> None:
        linked = CircularLinkedList([1])
        with pytest.raises(IndexError):
            linked.insert(2, 3)
