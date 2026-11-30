"""Stooge Sort.

A deliberately inefficient recursive sort: sort the first two thirds, then the
last two thirds, then the first two thirds again.

Time complexity:
    Best    : O(n^(log 1.5 3)) = O(n^2.7095)
    Average : O(n^(log 1.5 3))
    Worst   : O(n^(log 1.5 3))
Space    : O(log n) recursion stack
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def stooge_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using stooge sort and return it."""
    _stooge(items, 0, len(items) - 1)
    return items


def _stooge(items: MutableSequence[T], low: int, high: int) -> None:
    if low >= high:
        return

    # If the first element is bigger than the last, swap them.
    if items[low] > items[high]:
        items[low], items[high] = items[high], items[low]

    if high - low + 1 > 2:
        third = (high - low + 1) // 3
        _stooge(items, low, high - third)      # Sort the first two thirds.
        _stooge(items, low + third, high)      # Sort the last two thirds.
        _stooge(items, low, high - third)      # Sort the first two thirds again.


def main() -> None:
    data: List[int] = [2, 7, 1, 8, 0, 4, 9, 3]
    print("Before:", data)
    print("After :", stooge_sort(data))


if __name__ == "__main__":
    main()
