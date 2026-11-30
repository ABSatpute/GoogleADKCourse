"""Radix Sort.

Least-significant-digit (LSD) non-comparison sort for integers. Each digit
position is sorted with a stable counting sort, from the least significant
digit to the most significant one.

Negative numbers are supported: they are separated out, their absolute values
are sorted, and they are re-inserted in front of the positive numbers.

Time complexity:
    Best    : O(d * (n + k))
    Average : O(d * (n + k))
    Worst   : O(d * (n + k))
    Space   : O(n + k)
Stable  : Yes

d = number of digits, k = size of the digit alphabet (10 for base 10).
"""

from typing import List, MutableSequence


def radix_sort(items: MutableSequence[int]) -> MutableSequence[int]:
    """Sort a list of integers in-place using radix sort and return it."""
    if len(items) < 2:
        return items

    negatives = [abs(value) for value in items if value < 0]
    positives = [value for value in items if value >= 0]

    negatives = _radix_sort_abs(negatives)
    positives = _radix_sort_abs(positives)

    # Ascending absolute values reversed -> most negative first.
    sorted_items = [-value for value in reversed(negatives)] + positives

    for i, value in enumerate(sorted_items):
        items[i] = value

    return items


def _radix_sort_abs(values: List[int]) -> List[int]:
    """Sort a list of non-negative integers ascending using LSD radix sort."""
    if len(values) < 2:
        return values

    max_value = max(values)
    exp = 1
    while max_value // exp > 0:
        values = _counting_sort_by_digit(values, exp)
        exp *= 10

    return values


def _counting_sort_by_digit(values: List[int], exp: int) -> List[int]:
    """Stable counting sort of ``values`` by the digit at place ``exp``."""
    counts = [0] * 10
    for value in values:
        counts[(value // exp) % 10] += 1

    for i in range(1, 10):
        counts[i] += counts[i - 1]

    output = [0] * len(values)
    for i in range(len(values) - 1, -1, -1):
        digit = (values[i] // exp) % 10
        counts[digit] -= 1
        output[counts[digit]] = values[i]

    return output


def radix_sort_strings(items: List[str]) -> List[str]:
    """Sort equal-length lowercase strings using LSD radix sort."""
    if not items:
        return items
    length = len(items[0])
    if any(len(s) != length for s in items):
        raise ValueError("All strings must have the same length")

    output = list(items)
    for position in range(length - 1, -1, -1):
        counts = [0] * 26
        for word in output:
            counts[ord(word[position]) - ord("a")] += 1
        for i in range(1, 26):
            counts[i] += counts[i - 1]
        new_output = [""] * len(output)
        for word in reversed(output):
            index = ord(word[position]) - ord("a")
            counts[index] -= 1
            new_output[counts[index]] = word
        output = new_output
    return output


def main() -> None:
    data: List[int] = [170, 45, 75, -90, 802, 24, 2, 66, -1000]
    print("Before:", data)
    print("After :", radix_sort(data))
    print("Words :", radix_sort_strings(["bat", "cat", "ant"]))


if __name__ == "__main__":
    main()
