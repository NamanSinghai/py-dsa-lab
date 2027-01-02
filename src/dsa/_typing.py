"""Shared typing protocols for data structures."""

from typing import Any, Protocol


class SupportsOrdering(Protocol):
    """A value that supports strict less-than and greater-than comparisons."""

    def __lt__(self, other: Any) -> bool: ...

    def __gt__(self, other: Any) -> bool: ...
