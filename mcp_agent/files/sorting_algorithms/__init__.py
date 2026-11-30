"""A collection of famous sorting algorithms, one function per file.

Every algorithm exposes a ``sort(items)`` function that sorts a list in-place
and returns it, so all of them share the same calling convention::

    from sorting_algorithms import quick_sort

    data = [5, 3, 9, 1]
    quick_sort(data)          # data is now [1, 3, 5, 9]
"""

from .binary_insertion_sort import binary_insertion_sort
from .bitonic_sort import bitonic_sort
from .bubble_sort import bubble_sort, bubble_sort_v2
from .bucket_sort import bucket_sort
from .cocktail_sort import cocktail_sort
from .comb_sort import comb_sort
from .counting_sort import counting_sort
from .cycle_sort import cycle_sort
from .gnome_sort import gnome_sort
from .heap_sort import heap_sort
from .insertion_sort import insertion_sort
from .merge_sort import merge_sort
from .quick_sort import quick_sort, quick_sort_random
from .radix_sort import radix_sort
from .selection_sort import selection_sort
from .shell_sort import shell_sort
from .stooge_sort import stooge_sort

__all__ = [
    "binary_insertion_sort",
    "bitonic_sort",
    "bubble_sort",
    "bubble_sort_v2",
    "bucket_sort",
    "cocktail_sort",
    "comb_sort",
    "counting_sort",
    "cycle_sort",
    "gnome_sort",
    "heap_sort",
    "insertion_sort",
    "merge_sort",
    "quick_sort",
    "quick_sort_random",
    "radix_sort",
    "selection_sort",
    "shell_sort",
    "stooge_sort",
]
