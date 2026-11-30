"""Selection Sort.

Sorts the list by repeatedly selecting the minimum (or maximum) element from
the unsorted portion and placing it at the correct position.

Time complexity:
    Best    : O(n^2)
    Average : O(n^2)
    Worst   : O(n^2)
Space    : O(1)    (in-place)
Stable  : No
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def selection_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using selection sort and return it."""
    n = len(items)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):
            if items[j] < items[min_index]:
                min_index = j
        if min_index != i:
            items[i], items[min_index] = items[min_index], items[i]
    return items


def main() -> None:
    data: List[int] = [64, 25, 12, 22, 11, 90, 3]
    print("Before:", data)
    print("After :", selection_sort(data))


if __name__ == "__main__":
    main()
