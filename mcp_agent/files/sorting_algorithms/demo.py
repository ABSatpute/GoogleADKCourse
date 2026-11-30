"""Correctness checks + a small benchmark for every sorting algorithm.

Run it with::

    python demo.py
"""

import os
import random
import sys
import time
from typing import Callable, List, Tuple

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

SortFunction = Callable[[List[int]], List[int]]

# (name, function, stable?, works with (key, index) tuples?)
ALGORITHMS: List[Tuple[str, SortFunction, bool, bool]] = [
    ("Bubble Sort", bubble_sort, True, True),
    ("Selection Sort", selection_sort, False, True),
    ("Insertion Sort", insertion_sort, True, True),
    ("Shell Sort", shell_sort, False, True),
    ("Merge Sort", merge_sort, True, True),
    ("Quick Sort", quick_sort, False, True),
    ("Heap Sort", heap_sort, False, True),
    ("Counting Sort", counting_sort, True, False),
    ("Radix Sort", radix_sort, True, False),
    ("Bucket Sort", bucket_sort, True, False),
    ("Cocktail Sort", cocktail_sort, True, True),
    ("Binary Insertion Sort", binary_insertion_sort, True, True),
    ("Comb Sort", comb_sort, True, True),
    ("Cycle Sort", cycle_sort, False, True),
    ("Gnome Sort", gnome_sort, True, True),
    ("Stooge Sort", stooge_sort, True, True),
    ("Bitonic Sort", bitonic_sort, False, True),
]


def make_data(size: int, seed: int = 42) -> List[int]:
    """Build a reproducible random list of small integers."""
    rng = random.Random(seed)
    return [rng.randint(0, 1000) for _ in range(size)]


def check_correctness() -> bool:
    """Run every algorithm against several input shapes; return True if all pass."""
    rng = random.Random(7)
    cases: List[List[int]] = [
        [],
        [1],
        [2, 1],
        [1, 2, 3],
        [3, 3, 3, 3],
        [5, -1, 0, -10, 7, 3],
        list(range(20)),
        list(range(20, 0, -1)),
        [rng.randint(-50, 50) for _ in range(50)],
    ]

    all_ok = True
    for name, sort_fn, _stable, _tuples in ALGORITHMS:
        for original in cases:
            data = list(original)
            try:
                result = sort_fn(data)
            except Exception as exc:  # pragma: no cover - demo only
                print(f"  [FAIL] {name}: raised {exc!r} on {original}")
                all_ok = False
                continue

            if result != sorted(original):
                print(f"  [FAIL] {name}: got {result} expected {sorted(original)}")
                all_ok = False
        print(f"  [OK]   {name}")

    return all_ok


def check_stability() -> None:
    """Verify that the stable algorithms really are stable."""
    for name, sort_fn, is_stable, supports_tuples in ALGORITHMS:
        if not is_stable:
            print(f"  {name:<22} -> not stable (by design)")
            continue
        if not supports_tuples:
            print(f"  {name:<22} -> stable (integers only)")
            continue

        # Items are (key, original_index): a stable sort keeps equal keys in order.
        items = [(key, index) for index, key in enumerate([3, 1, 3, 1, 2, 3])]
        sort_fn(items)  # type: ignore[arg-type]
        keys = [key for key, _ in items]
        indexes = [index for _, index in items]
        expected = sorted(range(len(keys)), key=lambda i: keys[i])
        status = "stable" if indexes == expected else "NOT STABLE"
        print(f"  {name:<22} -> {status}")


def benchmark(size: int = 500) -> None:
    """Time every algorithm on a list of ``size`` random integers."""
    print(f"\nBenchmark on {size} random integers")
    print("-" * 52)
    original = make_data(size)
    for name, sort_fn, _stable, _tuples in ALGORITHMS:
        data = list(original)
        start = time.perf_counter()
        sort_fn(data)
        elapsed = time.perf_counter() - start
        print(f"  {name:<22} {elapsed * 1000:8.3f} ms")


def main() -> None:
    print("Correctness")
    print("-" * 52)
    ok = check_correctness()

    print("\nStability")
    print("-" * 52)
    check_stability()

    benchmark(size=500)

    print("\nAll tests passed!" if ok else "\nSome algorithms failed.")


if __name__ == "__main__":
    main()
