"""Quick Sort.

Divides the list around a pivot and recursively sorts the two partitions.
This implementation uses Lomuto partitioning with a median-of-three pivot and
always recurses on the smaller side (keeping recursion depth at O(log n)).

Time complexity:
    Best    : O(n log n)
    Average : O(n log n)
    Worst   : O(n^2)   (already sorted input with a bad pivot)
Space    : O(log n) average (in-place apart from the stack)
Stable  : No
"""

import random
from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def quick_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using quick sort and return it."""
    _quick_sort(items, 0, len(items) - 1)
    return items


def _quick_sort(items: MutableSequence[T], low: int, high: int) -> None:
    while low < high:
        pivot_index = _partition(items, low, high)
        # Recurse on the smaller partition, loop on the larger one.
        if pivot_index - low < high - pivot_index:
            _quick_sort(items, low, pivot_index - 1)
            low = pivot_index + 1
        else:
            _quick_sort(items, pivot_index + 1, high)
            high = pivot_index - 1


def _partition(items: MutableSequence[T], low: int, high: int) -> int:
    """Lomuto partition around a median-of-three pivot; returns pivot index."""
    mid = (low + high) // 2

    # Median-of-three: put the median value at the end of the range.
    if items[mid] < items[low]:
        items[mid], items[low] = items[low], items[mid]
    if items[high] < items[low]:
        items[high], items[low] = items[low], items[high]
    if items[high] < items[mid]:
        items[high], items[mid] = items[mid], items[high]

    pivot = items[high]
    i = low - 1
    for j in range(low, high):
        if items[j] <= pivot:
            i += 1
            items[i], items[j] = items[j], items[i]
    items[i + 1], items[high] = items[high], items[i + 1]
    return i + 1


def quick_sort_random(items: MutableSequence[T]) -> MutableSequence[T]:
    """Quick sort with a randomised pivot (avoids worst-case on sorted input)."""
    _quick_sort_random(items, 0, len(items) - 1)
    return items


def _quick_sort_random(items: MutableSequence[T], low: int, high: int) -> None:
    while low < high:
        pivot = random.randint(low, high)
        items[pivot], items[high] = items[high], items[pivot]
        p = _partition(items, low, high)
        if p - low < high - p:
            _quick_sort_random(items, low, p - 1)
            low = p + 1
        else:
            _quick_sort_random(items, p + 1, high)
            high = p - 1


def main() -> None:
    data: List[int] = [10, 80, 30, 90, 40, 50, 70, 20]
    print("Before:", data)
    print("After :", quick_sort(data))


if __name__ == "__main__":
    main()
