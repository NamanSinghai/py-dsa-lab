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
| Circular-array queue | Dynamically resizing ring buffer | Implemented |

### Trees and heaps

| Structure | Implementation | Status |
|---|---|---|
| Binary tree | Explicit nodes; preorder, inorder, postorder, and level-order traversals | Implemented |
| Binary search tree | Node-based; duplicate values ignored | Implemented |
| AVL tree | Self-balancing BST with single and double rotations | Implemented |
| Binary heap | Array-backed min-heap and max-heap | Implemented |
| Priority queue | Min-priority queue backed by a binary heap | Implemented |

Tree structures and heaps are implemented. The first adjacency-list graph implementation, including BFS and DFS, is now available.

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
    CircularArrayQueue,
    CircularLinkedList,
    Deque,
    DoublyLinkedList,
    LinkedList,
    Queue,
    Stack,
)
from dsa.trees import (
    AVLTree,
    BinaryHeap,
    BinarySearchTree,
    BinaryTree,
    BinaryTreeNode,
    PriorityQueue,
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

bst = BinarySearchTree[int]([10, 5, 15])
print(bst.inorder())  # [5, 10, 15]

heap = BinaryHeap[int]([5, 2, 8])
print(heap.pop())  # 2

priority_queue = PriorityQueue[int]([5, 2, 8])
print(priority_queue.dequeue())  # 2

tree = BinaryTree(BinaryTreeNode(1, BinaryTreeNode(2), BinaryTreeNode(3)))
print(tree.preorder())  # [1, 2, 3]

avl = AVLTree[int]([30, 20, 10])
print(avl.inorder())  # [10, 20, 30]
```

### Graphs

| Structure | Implementation | Status |
|---|---|---|
| Graph | Adjacency-list; directed/undirected; weighted/unweighted | Implemented |
| Graph traversal | Breadth-first search (BFS) and depth-first search (DFS) | Implemented |\n| Cycle detection | DFS-based directed and undirected cycle detection | Implemented |

```python
from dsa.graphs import Graph

graph = Graph[str](directed=False)
graph.add_edge("A", "B")
graph.add_edge("A", "C")
graph.add_edge("B", "D")

print(graph.bfs("A"))  # ["A", "B", "C", "D"]
print(graph.dfs("A"))  # ["A", "B", "D", "C"]
print(graph.has_path("A", "D"))  # True\n\nfrom dsa.graphs import has_cycle\n\nprint(has_cycle(graph))  # False

weighted = Graph[str](directed=True, weighted=True)
weighted.add_edge("start", "finish", 3.5)
print(weighted.get_edge_weight("start", "finish"))  # 3.5
```

## Run tests

```bash
pytest
```

## Design conventions

- Public operations have type hints and docstrings.
- Empty-container operations raise IndexError.
- Iteration follows insertion order where the structure has a linear iteration order; tree traversal methods document their traversal order.
- Circular linked-list iteration is bounded by the stored size.
- Each implementation documents its expected complexity.
- Tests cover normal behavior, boundaries, and error cases.
- Tree node types are public only where they are part of the intended construction API (currently, BinaryTreeNode).

## Roadmap

- [x] Project packaging and initial linear structures
- [x] Doubly and circular linked lists
- [x] Deque and circular-array queue
- [x] Binary trees, BSTs, AVL trees, heaps, and priority queues
- [ ] Tries
- [ ] Hash tables
- [x] Adjacency-list graphs, BFS, DFS, reachability, and cycle detection
- [ ] Searching, sorting, and other algorithms
- [ ] Benchmarks, diagrams, and expanded documentation

## License

MIT
