"""Bubble Sort.

Repeatedly steps through the list, compares adjacent elements and swaps them
if they are in the wrong order. The pass-through is repeated until the list is
sorted.

Time complexity:
    Best    : O(n)    (with the early-exit optimisation below)
    Average : O(n^2)
    Worst   : O(n^2)
Space    : O(1)    (in-place)
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def bubble_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using bubble sort and return it."""
    n = len(items)
    for end in range(n - 1, 0, -1):
        swapped = False
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        if not swapped:  # Already sorted -> stop early.
            break
    return items


def bubble_sort_v2(items: MutableSequence[T]) -> MutableSequence[T]:
    """Bubble sort that always compares the whole list on every pass."""
    n = len(items)
    for i in range(n):
        for j in range(0, n - i - 1):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items


def main() -> None:
    data: List[int] = [5, 2, 9, 1, 5, 6, -3, 0]
    print("Before:", data)
    print("After :", bubble_sort(data))


if __name__ == "__main__":
    main()
