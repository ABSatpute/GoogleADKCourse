"""Cycle Sort.

An in-place, comparison-based sort that minimises the number of writes: every
element is written at most once. It is not stable and is only efficient when
the number of distinct values is small.

Time complexity:
    Best    : O(n)
    Average : O(n^2)
    Worst   : O(n^2)
Space    : O(1)    (in-place)
Stable  : No
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def cycle_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using cycle sort and return it."""
    n = len(items)

    for cycle_start in range(0, n - 1):
        item = items[cycle_start]

        # Find the position where the item belongs.
        pos = cycle_start
        for i in range(cycle_start + 1, n):
            if items[i] < item:
                pos += 1

        # Already in the right place -> nothing to do for this cycle.
        if pos == cycle_start:
            continue

        # Skip duplicates of the item (bounded so we never run off the list).
        while pos < n - 1 and item == items[pos]:
            pos += 1
        items[pos], item = item, items[pos]

        # Rotate the remaining elements of the cycle.
        while pos != cycle_start:
            pos = cycle_start
            for i in range(cycle_start + 1, n):
                if items[i] < item:
                    pos += 1
            while pos < n - 1 and item == items[pos]:
                pos += 1
            items[pos], item = item, items[pos]

    return items


def main() -> None:
    data: List[int] = [1, 20, 6, 4, 3, 2, 1, 1, 0]
    print("Before:", data)
    print("After :", cycle_sort(data))


if __name__ == "__main__":
    main()
