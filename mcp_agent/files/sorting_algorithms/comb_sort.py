"""Comb Sort.

An enhanced bubble sort that uses a shrinking gap (the "comb"), which helps
small values move much faster towards the front than in plain bubble sort.

Time complexity:
    Best    : O(n)
    Average : O(n^2 / 2^p)   (p ~ number of shrink passes, effectively ~O(n log n))
    Worst   : O(n^2)
Space    : O(1)    (in-place)
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def comb_sort(items: MutableSequence[T], shrink: float = 1.3) -> MutableSequence[T]:
    """Sort ``items`` in-place using comb sort and return it."""
    gap = len(items)
    swapped = True

    while gap > 1 or swapped:
        gap = max(1, int(gap / shrink))
        swapped = False

        for i in range(len(items) - gap):
            if items[i] > items[i + gap]:
                items[i], items[i + gap] = items[i + gap], items[i]
                swapped = True

    return items


def main() -> None:
    data: List[int] = [8, 4, 1, 56, 3, -44, 23, -6, 28, 0]
    print("Before:", data)
    print("After :", comb_sort(data))


if __name__ == "__main__":
    main()
