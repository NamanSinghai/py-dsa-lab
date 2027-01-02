# py-dsa-lab

A hands-on Python laboratory for implementing data structures and algorithms from scratch, understanding their internals, and exploring performance through practical experiments.

## Project goals

- **Learn by implementation:** build core data structures without hiding their mechanics behind existing implementations.
- **Engineer for reuse:** use clear APIs, Python type hints, generics, tests, and packaging conventions.
- **Understand trade-offs:** document time and space complexity and compare alternative implementations.
- **Experiment:** add examples and benchmarks as the project grows.

## Current status

### Linear data structures

| Structure | Implementation | Status |
|---|---|---|
| Stack | Dynamic-array-backed | Implemented |
| Queue | Singly-linked-node-backed | Implemented |
| Singly linked list | Node-based | Implemented |
| Doubly linked list | Head/tail with bidirectional links | Implemented |
| Circular linked list | Tail reference with circular next links | Implemented |
| Deque | Doubly-linked-node-backed | Implemented |
| Circular-array queue | Dynamically resizing ring buffer | Implemented |\n\n### Trees and heaps\n\n| Structure | Implementation | Status |\n|---|---|---|\n| Binary tree | Explicit nodes; preorder, inorder, postorder, and level-order traversals | Implemented |\n| Binary search tree | Node-based; duplicate values ignored | Implemented |\n| AVL tree | Self-balancing BST with single and double rotations | Implemented |\n| Binary heap | Array-backed min-heap and max-heap | Implemented |\n| Priority queue | Min-priority queue backed by a binary heap | Implemented |

Tree structures and heaps are now implemented. Hashing, graphs, and algorithms will follow in later milestones.

## Installation

Requires Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Quick start

```python
from dsa.linear import (
    AVLTree,\n    BinaryHeap,\n    BinarySearchTree,\n    BinaryTree,\n    BinaryTreeNode,\n    PriorityQueue,\n    CircularArrayQueue,
    CircularLinkedList,
    Deque,
    DoublyLinkedList,
    LinkedList,
    Queue,
    Stack,
)

stack = Stack[int]()
stack.push(10)
stack.push(20)
print(stack.pop())  # 20

queue = Queue[str]()
queue.enqueue("first")
queue.enqueue("second")
print(queue.dequeue())  # first

linked_list = LinkedList[int]([10, 20])
linked_list.prepend(5)
print(list(linked_list))  # [5, 10, 20]

doubly = DoublyLinkedList[int]([1, 2, 3])
print(list(reversed(doubly)))  # [3, 2, 1]

circular = CircularLinkedList[int]([1, 2, 3])
print(list(circular))  # [1, 2, 3]

deque = Deque[int]([2, 3])
deque.appendleft(1)
print(deque.popleft())  # 1

ring_queue = CircularArrayQueue[int](initial_capacity=2)
ring_queue.enqueue(10)
ring_queue.enqueue(20)
print(ring_queue.dequeue())  # 10
```

## Run tests

```bash
pytest
```

## Design conventions

- Public operations have type hints and docstrings.
- Empty-container operations raise `IndexError`.
- Iteration follows insertion order; circular iteration is bounded by the stored size.
- Each implementation documents its expected complexity.
- Tests cover normal behavior, boundaries, and error cases.

## Roadmap

- [x] Project packaging and initial linear structures
- [x] Doubly and circular linked lists
- [x] Deque and circular-array queue
- [x] Binary trees, BSTs, AVL trees, heaps, and priority queues\n- [ ] Tries
- [ ] Hash tables
- [ ] Graph representations and traversals
- [ ] Searching, sorting, and other algorithms
- [ ] Benchmarks, diagrams, and expanded documentation

## License

MIT
