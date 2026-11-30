"""Binary Insertion Sort.

Insertion sort that finds the insertion position with a binary search instead
of a linear scan. The shifting is still linear, so the overall complexity
remains O(n^2), but comparisons drop to O(n log n).

Time complexity:
    Best    : O(n)    (already sorted input)
    Average : O(n^2)
    Worst   : O(n^2)
Space    : O(1)    (in-place)
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def binary_insertion_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using binary insertion sort and return it."""
    for i in range(1, len(items)):
        key = items[i]
        position = _bisect_right(items, key, 0, i)
        # Shift everything from position..i-1 one slot to the right.
        items[position + 1 : i + 1] = items[position:i]
        items[position] = key
    return items


def _bisect_right(items: MutableSequence[T], key: T, low: int, high: int) -> int:
    """Return the index of the first element greater than ``key`` in [low, high)."""
    while low < high:
        mid = (low + high) // 2
        if key < items[mid]:
            high = mid
        else:
            low = mid + 1
    return low


def main() -> None:
    data: List[int] = [9, 4, 7, 3, -1, 0, 22, 5]
    print("Before:", data)
    print("After :", binary_insertion_sort(data))


if __name__ == "__main__":
    main()
