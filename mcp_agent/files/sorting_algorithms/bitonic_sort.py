"""Bitonic Sort.

A parallel-friendly comparison sort built on bitonic sequences. It sorts
power-of-two sized lists; for other sizes the list is padded with a sentinel
value larger than every element and the padding is removed afterwards.

Time complexity:
    Best    : O(n log^2 n)
    Average : O(n log^2 n)
    Worst   : O(n log^2 n)
Space    : O(n)
Stable  : No
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def bitonic_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using bitonic sort and return it."""
    n = len(items)
    if n < 2:
        return items

    size = 1
    while size < n:
        size *= 2

    # Pad with a sentinel larger than every element.
    maximum = max(items)
    padded: List = list(items) + [maximum] * (size - n)

    for k in range(2, size + 1):
        j = k // 2
        while j > 0:
            for i in range(size):
                partner = i ^ j
                if partner > i:
                    if (i & k) == 0:
                        if padded[i] > padded[partner]:
                            padded[i], padded[partner] = padded[partner], padded[i]
                    else:
                        if padded[i] < padded[partner]:
                            padded[i], padded[partner] = padded[partner], padded[i]
            j //= 2

    for i in range(n):
        items[i] = padded[i]

    return items


def main() -> None:
    data: List[int] = [3, 7, 1, 9, 4, 0, 12, 5]
    print("Before:", data)
    print("After :", bitonic_sort(data))


if __name__ == "__main__":
    main()
