"""Merge Sort.

Classic divide-and-conquer algorithm: split the list in half, sort each half
recursively, then merge the two sorted halves.

Time complexity:
    Best    : O(n log n)
    Average : O(n log n)
    Worst   : O(n log n)
Space    : O(n)    (auxiliary buffer)
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def merge_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using merge sort and return it."""
    n = len(items)
    if n < 2:
        return items

    buffer: List[T] = [items[i] for i in range(n)]

    def _sort(lo: int, hi: int) -> None:
        """Sort the half-open range [lo, hi) of ``items``."""
        if hi - lo < 2:
            return
        mid = (lo + hi) // 2
        _sort(lo, mid)
        _sort(mid, hi)

        # Merge the two sorted halves into the buffer, then copy back.
        i, j, k = lo, mid, lo
        while i < mid and j < hi:
            if items[i] <= items[j]:
                buffer[k] = items[i]
                i += 1
            else:
                buffer[k] = items[j]
                j += 1
            k += 1
        while i < mid:
            buffer[k] = items[i]
            i += 1
            k += 1
        while j < hi:
            buffer[k] = items[j]
            j += 1
            k += 1

        for idx in range(lo, hi):
            items[idx] = buffer[idx]

    _sort(0, n)
    return items


def merge(left: List, right: List) -> List:
    """Return a new sorted list merging two already-sorted lists."""
    result: List = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def main() -> None:
    data: List[int] = [38, 27, 43, 3, 9, 82, 10, -5]
    print("Before:", data)
    print("After :", merge_sort(data))


if __name__ == "__main__":
    main()
