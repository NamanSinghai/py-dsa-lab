"""Tests for binary trees, search trees, AVL trees, and heaps."""

import pytest

from dsa.trees import (
    AVLTree,
    BinaryHeap,
    BinarySearchTree,
    BinaryTree,
    BinaryTreeNode,
    PriorityQueue,
)


def sample_tree() -> BinaryTree[int]:
    root = BinaryTreeNode(
        1,
        BinaryTreeNode(2, BinaryTreeNode(4), BinaryTreeNode(5)),
        BinaryTreeNode(3, BinaryTreeNode(6), BinaryTreeNode(7)),
    )
    return BinaryTree(root)


class TestBinaryTree:
    def test_traversal_orders(self) -> None:
        tree = sample_tree()
        assert tree.preorder() == [1, 2, 4, 5, 3, 6, 7]
        assert tree.inorder() == [4, 2, 5, 1, 6, 3, 7]
        assert tree.postorder() == [4, 5, 2, 6, 7, 3, 1]
        assert tree.level_order() == [1, 2, 3, 4, 5, 6, 7]
        assert list(tree) == tree.level_order()
        assert len(tree) == 7

    def test_empty_tree(self) -> None:
        tree: BinaryTree[int] = BinaryTree()
        assert tree.preorder() == []
        assert tree.inorder() == []
        assert tree.postorder() == []
        assert tree.level_order() == []
        assert len(tree) == 0


class TestBinarySearchTree:
    def test_insert_search_and_sorted_iteration(self) -> None:
        tree = BinarySearchTree[int]([8, 3, 10, 1, 6, 14, 4, 7, 13])
        assert list(tree) == [1, 3, 4, 6, 7, 8, 10, 13, 14]
        assert tree.search(6)
        assert not tree.search(99)
        assert not tree.insert(6)
        assert len(tree) == 9

    def test_minimum_maximum_and_empty_errors(self) -> None:
        tree = BinarySearchTree[int]([5, 2, 9, 1, 7])
        assert tree.minimum() == 1
        assert tree.maximum() == 9
        empty: BinarySearchTree[int] = BinarySearchTree()
        with pytest.raises(IndexError):
            empty.minimum()
        with pytest.raises(IndexError):
            empty.maximum()

    @pytest.mark.parametrize(
        ("values", "target", "expected"),
        [
            ([5, 3, 7, 2, 4, 6, 8], 2, [3, 4, 5, 6, 7, 8]),
            ([5, 3, 7, 2, 4, 6, 8], 3, [2, 4, 5, 6, 7, 8]),
            ([5, 3, 7, 2, 4, 6, 8], 5, [2, 3, 4, 6, 7, 8]),
        ],
    )
    def test_delete_leaf_one_child_and_two_children(
        self, values: list[int], target: int, expected: list[int]
    ) -> None:
        tree = BinarySearchTree(values)
        assert tree.delete(target)
        assert list(tree) == expected
        assert len(tree) == len(expected)
        assert not tree.delete(target)

    def test_delete_root_until_empty(self) -> None:
        tree = BinarySearchTree[int]([2, 1, 3])
        assert tree.delete(2)
        assert list(tree) == [1, 3]
        assert tree.delete(1)
        assert tree.delete(3)
        assert not tree
        assert len(tree) == 0


class TestAVLTree:
    @pytest.mark.parametrize(
        "values",
        [
            [30, 20, 10],  # LL
            [10, 20, 30],  # RR
            [30, 10, 20],  # LR
            [10, 30, 20],  # RL
        ],
    )
    def test_all_rotation_cases(self, values: list[int]) -> None:
        tree = AVLTree(values)
        assert list(tree) == [10, 20, 30]
        assert tree.height == 2

    def test_insert_delete_and_balance_under_sorted_input(self) -> None:
        tree = AVLTree[int]()
        for value in range(100):
            assert tree.insert(value)
        assert list(tree) == list(range(100))
        assert tree.height <= 7
        assert not tree.insert(50)
        for value in range(0, 100, 2):
            assert tree.delete(value)
        assert list(tree) == list(range(1, 100, 2))
        assert tree.height <= 7
        assert not tree.delete(200)

    def test_search_and_empty_tree(self) -> None:
        tree = AVLTree[int]([4, 2, 6, 1, 3, 5, 7])
        assert tree.search(5)
        assert not tree.search(8)
        assert len(tree) == 7
        empty: AVLTree[int] = AVLTree()
        assert empty.height == 0
        assert not empty


class TestBinaryHeap:
    def test_min_heap_push_pop(self) -> None:
        heap = BinaryHeap[int]()
        for value in (5, 3, 8, 1, 2):
            heap.push(value)
        assert heap.peek() == 1
        assert [heap.pop() for _ in range(5)] == [1, 2, 3, 5, 8]
        assert not heap

    def test_max_heap(self) -> None:
        heap = BinaryHeap([5, 3, 8, 1, 2], min_heap=False)
        assert [heap.pop() for _ in range(5)] == [8, 5, 3, 2, 1]

    def test_heapify_and_empty_errors(self) -> None:
        heap = BinaryHeap([9, 4, 7, 1, 0, 3])
        assert heap.peek() == 0
        assert [heap.pop() for _ in range(6)] == [0, 1, 3, 4, 7, 9]
        with pytest.raises(IndexError):
            heap.peek()
        with pytest.raises(IndexError):
            heap.pop()

    def test_clear_and_storage_iteration(self) -> None:
        heap = BinaryHeap([3, 1, 2])
        assert sorted(heap) == [1, 2, 3]
        heap.clear()
        assert not heap
        assert len(heap) == 0


class TestPriorityQueue:
    def test_smallest_first(self) -> None:
        queue = PriorityQueue([4, 1, 3])
        queue.enqueue(2)
        assert queue.peek() == 1
        assert [queue.dequeue() for _ in range(4)] == [1, 2, 3, 4]
        assert queue.is_empty()

    def test_empty_errors(self) -> None:
        queue: PriorityQueue[int] = PriorityQueue()
        with pytest.raises(IndexError):
            queue.peek()
        with pytest.raises(IndexError):
            queue.dequeue()
