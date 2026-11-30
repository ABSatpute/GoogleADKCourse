"""Heap Sort.

Builds a max-heap from the list and then repeatedly moves the root (largest
element) to the end of the heap and restores the heap property.

Time complexity:
    Best    : O(n log n)
    Average : O(n log n)
    Worst   : O(n log n)
Space    : O(1)    (in-place)
Stable  : No
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def heap_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using heap sort and return it."""
    n = len(items)

    # Build the max-heap (bottom-up, O(n)).
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(items, i, n)

    # Repeatedly move the max to the end.
    for end in range(n - 1, 0, -1):
        items[0], items[end] = items[end], items[0]
        _sift_down(items, 0, end)

    return items


def _sift_down(items: MutableSequence[T], root: int, size: int) -> None:
    """Restore the max-heap property for the subtree rooted at ``root``."""
    while True:
        largest = root
        left = 2 * root + 1
        right = 2 * root + 2

        if left < size and items[left] > items[largest]:
            largest = left
        if right < size and items[right] > items[largest]:
            largest = right

        if largest == root:
            return

        items[root], items[largest] = items[largest], items[root]
        root = largest


def main() -> None:
    data: List[int] = [4, 10, 3, 5, 1, 22, 8, 0]
    print("Before:", data)
    print("After :", heap_sort(data))


if __name__ == "__main__":
    main()
