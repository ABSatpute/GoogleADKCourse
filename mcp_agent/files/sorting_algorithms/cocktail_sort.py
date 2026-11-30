"""Cocktail Shaker Sort (Bidirectional Bubble Sort).

An improved bubble sort that alternates the direction of the passes, so small
values can travel to the front quickly as well as large values to the back.

Time complexity:
    Best    : O(n)
    Average : O(n^2)
    Worst   : O(n^2)
Space    : O(1)    (in-place)
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def cocktail_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using cocktail shaker sort and return it."""
    low = 0
    high = len(items) - 1

    while low < high:
        swapped = False

        # Forward pass: smallest element bubbles to the front.
        for i in range(low, high):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        low += 1

        # Backward pass: largest element bubbles to the back.
        for i in range(high - 1, low - 1, -1):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
                swapped = True
        high -= 1

        if not swapped:
            break

    return items


def main() -> None:
    data: List[int] = [5, 1, 4, 2, 8, 0, 2, 3, -1]
    print("Before:", data)
    print("After :", cocktail_sort(data))


if __name__ == "__main__":
    main()
