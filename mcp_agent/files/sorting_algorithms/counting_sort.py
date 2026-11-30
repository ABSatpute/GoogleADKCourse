"""Counting Sort.

Non-comparison sort for integers: counts how many times each value occurs and
then rebuilds the list from those counts. Negative numbers are supported.

Time complexity:
    Best    : O(n + k)
    Average : O(n + k)
    Worst   : O(n + k)
    Space   : O(k)    (k = number of distinct keys / value range)
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def counting_sort(items: MutableSequence[int]) -> MutableSequence[int]:
    """Sort a list of integers in-place using counting sort and return it."""
    if len(items) < 2:
        return items

    minimum = min(items)
    maximum = max(items)
    range_size = maximum - minimum + 1

    counts = [0] * range_size
    for value in items:
        counts[value - minimum] += 1

    # Write the sorted values back into the original list.
    index = 0
    for offset, count in enumerate(counts):
        value = offset + minimum
        for _ in range(count):
            items[index] = value
            index += 1

    return items


def counting_sort_strings(items: List[str]) -> List[str]:
    """Counting sort for lowercase strings of equal length (radix-style)."""
    if not items:
        return items
    length = len(items[0])
    if any(len(s) != length for s in items):
        raise ValueError("All strings must have the same length")

    output = [""] * len(items)
    for position in range(length):
        counts = [0] * 26
        for word in items:
            counts[ord(word[position]) - ord("a")] += 1
        for i in range(1, 26):
            counts[i] += counts[i - 1]
        for word in reversed(items):
            index = ord(word[position]) - ord("a")
            counts[index] -= 1
            output[counts[index]] = word
    return output


def main() -> None:
    data: List[int] = [4, 2, 2, 8, 3, 3, 1, -5, 0]
    print("Before:", data)
    print("After :", counting_sort(data))
    print("Words :", counting_sort_strings(["banana", "apple", "cherry"]))


if __name__ == "__main__":
    main()
