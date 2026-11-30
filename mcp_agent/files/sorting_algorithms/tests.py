"""Unit tests for every sorting algorithm.

Run them with::

    python -m unittest sorting_algorithms.tests -v     # from the parent folder
    python tests.py                                    # from inside the folder
"""

import os
import random
import sys
import unittest

try:  # Normal package import.
    from sorting_algorithms import (
        binary_insertion_sort,
        bitonic_sort,
        bubble_sort,
        bucket_sort,
        cocktail_sort,
        comb_sort,
        counting_sort,
        cycle_sort,
        gnome_sort,
        heap_sort,
        insertion_sort,
        merge_sort,
        quick_sort,
        radix_sort,
        selection_sort,
        shell_sort,
        stooge_sort,
    )
except ImportError:  # Fallback: run this file directly from inside the folder.
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from sorting_algorithms import (
        binary_insertion_sort,
        bitonic_sort,
        bubble_sort,
        bucket_sort,
        cocktail_sort,
        comb_sort,
        counting_sort,
        cycle_sort,
        gnome_sort,
        heap_sort,
        insertion_sort,
        merge_sort,
        quick_sort,
        radix_sort,
        selection_sort,
        shell_sort,
        stooge_sort,
    )

# Algorithms that work with any mutually comparable items (e.g. strings).
COMPARISON_SORTS = [
    bubble_sort,
    selection_sort,
    insertion_sort,
    shell_sort,
    merge_sort,
    quick_sort,
    heap_sort,
    cocktail_sort,
    binary_insertion_sort,
    comb_sort,
    cycle_sort,
    gnome_sort,
    stooge_sort,
    bitonic_sort,
]

# Algorithms that work with numbers only.
NUMERIC_SORTS = COMPARISON_SORTS + [counting_sort, radix_sort, bucket_sort]

# Algorithms that are stable.
STABLE_SORTS = [
    bubble_sort,
    insertion_sort,
    merge_sort,
    counting_sort,
    radix_sort,
    cocktail_sort,
    binary_insertion_sort,
    comb_sort,
    gnome_sort,
    stooge_sort,
]


class SortingAlgorithmTests(unittest.TestCase):
    """Every algorithm must sort arbitrary input identically to ``sorted()``."""

    def test_empty_list(self) -> None:
        for sort_fn in NUMERIC_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                self.assertEqual(sort_fn([]), [])

    def test_single_element(self) -> None:
        for sort_fn in NUMERIC_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                self.assertEqual(sort_fn([42]), [42])

    def test_two_elements(self) -> None:
        for sort_fn in NUMERIC_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                self.assertEqual(sort_fn([2, 1]), [1, 2])
                self.assertEqual(sort_fn([1, 2]), [1, 2])

    def test_random_lists(self) -> None:
        rng = random.Random(1234)
        for sort_fn in NUMERIC_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                for _ in range(10):
                    size = rng.randint(1, 60)
                    data = [rng.randint(-100, 100) for _ in range(size)]
                    expected = sorted(data)
                    self.assertEqual(sort_fn(list(data)), expected)

    def test_duplicates(self) -> None:
        for sort_fn in NUMERIC_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                data = [5, 5, 1, 5, 1, 1, 9, 9, 9]
                self.assertEqual(sort_fn(list(data)), sorted(data))

    def test_already_sorted(self) -> None:
        for sort_fn in NUMERIC_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                data = list(range(30))
                self.assertEqual(sort_fn(list(data)), data)

    def test_reverse_sorted(self) -> None:
        for sort_fn in NUMERIC_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                data = list(range(30, 0, -1))
                self.assertEqual(sort_fn(list(data)), list(range(1, 31)))

    def test_all_equal(self) -> None:
        for sort_fn in NUMERIC_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                data = [7] * 20
                self.assertEqual(sort_fn(list(data)), data)

    def test_strings(self) -> None:
        for sort_fn in COMPARISON_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                data = ["pear", "apple", "orange", "banana"]
                self.assertEqual(sort_fn(list(data)), sorted(data))

    def test_sorts_in_place(self) -> None:
        for sort_fn in NUMERIC_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                data = [3, 1, 2]
                result = sort_fn(data)
                self.assertIs(result, data)
                self.assertEqual(data, [1, 2, 3])


class StabilityTests(unittest.TestCase):
    """Stable algorithms must preserve the relative order of equal keys."""

    def test_stable_algorithms(self) -> None:
        for sort_fn in STABLE_SORTS:
            with self.subTest(sort_fn=sort_fn.__name__):
                if sort_fn in (counting_sort, radix_sort, bucket_sort):
                    continue  # These only accept plain numbers.
                items = [(key, index) for index, key in enumerate([3, 1, 3, 1, 2, 3])]
                sort_fn(items)  # type: ignore[arg-type]
                keys = [key for key, _ in items]
                indexes = [index for _, index in items]
                self.assertEqual(keys, sorted(keys))
                self.assertEqual(indexes, sorted(indexes))


class SpecificAlgorithmTests(unittest.TestCase):
    """Extra checks for algorithms with special requirements."""

    def test_counting_sort_with_negatives(self) -> None:
        data = [-5, 3, -5, 0, 12, -1]
        self.assertEqual(counting_sort(data), [-5, -5, -1, 0, 3, 12])

    def test_radix_sort_with_negatives(self) -> None:
        data = [170, 45, -90, 802, 24, -2, 66, -1000]
        self.assertEqual(radix_sort(data), [-1000, -90, -2, 24, 45, 66, 170, 802])

    def test_radix_sort_strings(self) -> None:
        from sorting_algorithms.radix_sort import radix_sort_strings

        data = ["bat", "cat", "ant", "art"]
        self.assertEqual(radix_sort_strings(data), ["ant", "art", "bat", "cat"])

    def test_merge_sort_merge_helper(self) -> None:
        from sorting_algorithms.merge_sort import merge

        self.assertEqual(merge([1, 3, 5], [2, 4]), [1, 2, 3, 4, 5])

    def test_bucket_sort_distribution(self) -> None:
        data = [0.42, 0.32, 0.23, 0.52, 0.25, 0.35]
        self.assertEqual(bucket_sort(list(data), 5), sorted(data))

    def test_bitonic_sort_non_power_of_two(self) -> None:
        data = [3, 7, 1, 9, 4, 0, 12, 5, 11]
        self.assertEqual(bitonic_sort(data), sorted(data))

    def test_shell_sort_variants(self) -> None:
        from sorting_algorithms.shell_sort import shell_sort_ciura

        data = [12, 34, 54, 2, 3, 1, 5, 6, 7, 8, 9, 10]
        self.assertEqual(shell_sort_ciura(list(data)), sorted(data))

    def test_quick_sort_random_variant(self) -> None:
        from sorting_algorithms.quick_sort import quick_sort_random

        data = [5, 3, 8, 1, 9, 2, 7]
        self.assertEqual(quick_sort_random(list(data)), sorted(data))

    def test_bubble_sort_v2(self) -> None:
        from sorting_algorithms.bubble_sort import bubble_sort_v2

        data = [5, 3, 8, 1, 9, 2, 7]
        self.assertEqual(bubble_sort_v2(list(data)), sorted(data))


if __name__ == "__main__":
    unittest.main(verbosity=2)
