"""Shell Sort.

A generalised form of insertion sort: elements are sorted using a sequence of
gap sizes (the "shell sequence"), and the gap is reduced until it reaches 1.

Time complexity:
    Best    : O(n log n)
    Average : O(n^1.3) ~ O(n^2) depending on the gap sequence
    Worst   : O(n^2)
Space    : O(1)    (in-place)
Stable  : No
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def shell_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using Shell sort and return it."""
    n = len(items)
    gap = n // 2
    while gap > 0:
        for i in range(gap, n):
            temp = items[i]
            j = i
            while j >= gap and items[j - gap] > temp:
                items[j] = items[j - gap]
                j -= gap
            items[j] = temp
        gap //= 2
    return items


def shell_sort_ciura(items: MutableSequence[T]) -> MutableSequence[T]:
    """Shell sort using the Ciura gap sequence (1, 4, 10, 23, 57, ...)."""
    n = len(items)
    gaps = [1]
    while gaps[-1] < n // 2:
        gaps.append(int(gaps[-1] * 2.25))

    for gap in reversed(gaps):
        if gap >= n:
            continue
        for i in range(gap, n):
            temp = items[i]
            j = i
            while j >= gap and items[j - gap] > temp:
                items[j] = items[j - gap]
                j -= gap
            items[j] = temp
    return items


def main() -> None:
    data: List[int] = [12, 34, 54, 2, 3, 1, 5, 6, 7, 8, 9, 10]
    print("Before:", data)
    print("After :", shell_sort(data))


if __name__ == "__main__":
    main()
