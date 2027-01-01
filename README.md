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
| Doubly linked list | — | Planned |
| Circular linked list | — | Planned |
| Deque | — | Planned |

Trees, hashing, graphs, and algorithms will follow in later milestones.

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
from dsa.linear import LinkedList, Queue, Stack

stack = Stack[int]()
stack.push(10)
stack.push(20)
print(stack.pop())  # 20

queue = Queue[str]()
queue.enqueue("first")
queue.enqueue("second")
print(queue.dequeue())  # first

linked_list = LinkedList[int]()
linked_list.append(10)
linked_list.append(20)
linked_list.prepend(5)
print(list(linked_list))  # [5, 10, 20]
```

## Run tests

```bash
pytest
```

## Design conventions

- Public operations have type hints and docstrings.
- Empty-container operations raise `IndexError`.
- Iteration follows insertion order.
- Each implementation documents its expected complexity.
- Tests cover normal behavior, boundaries, and error cases.

## Roadmap

- [x] Project packaging and initial linear structures
- [ ] Doubly and circular linked lists
- [ ] Deque and circular-array queue
- [ ] Trees, heaps, and tries
- [ ] Hash tables
- [ ] Graph representations and traversals
- [ ] Searching, sorting, and other algorithms
- [ ] Benchmarks, diagrams, and expanded documentation

## License

MIT
