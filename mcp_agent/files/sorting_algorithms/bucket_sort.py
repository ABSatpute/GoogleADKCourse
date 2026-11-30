"""Bucket Sort.

Distributes the elements into buckets based on their value range, sorts each
bucket (here with insertion sort) and concatenates the results.

Time complexity:
    Best    : O(n + k)          (evenly distributed data)
    Average : O(n + k)
    Worst   : O(n^2)           (all elements in one bucket)
    Space   : O(n + k)
Stable  : Yes
"""

from typing import List, MutableSequence, TypeVar

T = TypeVar("T")


def bucket_sort(items: MutableSequence[float], bucket_count: int = 10) -> MutableSequence[float]:
    """Sort numbers in-place using bucket sort and return the list."""
    if len(items) < 2:
        return items
    if bucket_count <= 0:
        raise ValueError("bucket_count must be positive")

    minimum = min(items)
    maximum = max(items)
    span = maximum - minimum
    if span == 0:
        return items

    buckets: List[List[float]] = [[] for _ in range(bucket_count)]
    for value in items:
        index = int((value - minimum) / span * bucket_count)
        if index >= bucket_count:  # Guard against floating point drift.
            index = bucket_count - 1
        buckets[index].append(value)

    position = 0
    for bucket in buckets:
        insertion_sort(bucket)
        for value in bucket:
            items[position] = value
            position += 1

    return items


def insertion_sort(values: List[float]) -> List[float]:
    """Insertion sort used to sort each individual bucket."""
    for i in range(1, len(values)):
        key = values[i]
        j = i - 1
        while j >= 0 and values[j] > key:
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = key
    return values


def main() -> None:
    data: List[float] = [0.42, 0.32, 0.23, 0.52, 0.25, 0.35, 0.11, 0.01]
    print("Before:", data)
    print("After :", bucket_sort(data, bucket_count=5))


if __name__ == "__main__":
    main()
