"""Gnome Sort.

A simple, humorous algorithm: it compares the current element with the one
before it and swaps them while the current element is smaller, like a gnome
sorting flower pots on a shelf.

Time complexity:
    Best    : O(n)
    Average : O(n^2)
    Worst   : O(n^2)
Space    : O(1)    (in-place)
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def gnome_sort(items: MutableSequence[T]) -> MutableSequence[T]:
    """Sort ``items`` in-place using gnome sort and return it."""
    i = 1
    n = len(items)

    while i < n:
        if i == 0 or items[i - 1] <= items[i]:
            i += 1
        else:
            items[i - 1], items[i] = items[i], items[i - 1]
            i -= 1

    return items


def main() -> None:
    data: List[int] = [34, 2, 10, 9, 8.5, 45, 1]
    print("Before:", data)
    print("After :", gnome_sort(data))


if __name__ == "__main__":
    main()
