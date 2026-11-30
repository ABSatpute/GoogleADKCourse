"""Insertion Sort.

Builds the sorted output one element at a time: each element is inserted into
the correct position inside the already-sorted prefix.

Time complexity:
    Best    : O(n)    (already sorted input)
    Average : O(n^2)
    Worst   : O(n^2)
Space    : O(1)    (in-place)
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def insertion_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using insertion sort and return it."""
    for i in range(1, len(items)):
        key = items[i]
        j = i - 1
        while j >= 0 and items[j] > key:
            items[j + 1] = items[j]
            j -= 1
        items[j + 1] = key
    return items


def main() -> None:
    data: List[int] = [12, 11, 13, 5, 6, -7, 42]
    print("Before:", data)
    print("After :", insertion_sort(data))


if __name__ == "__main__":
    main()
