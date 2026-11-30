# Sorting Algorithms in Python

One file per famous sorting algorithm. Every algorithm exposes the same API:

```python
sort(items)  # sorts the list in-place and returns it
```

## Files

| File | Algorithm | Best | Average | Worst | Space | Stable |
|------|-----------|------|---------|-------|-------|--------|
| `bubble_sort.py` | Bubble Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| `selection_sort.py` | Selection Sort | O(n²) | O(n²) | O(n²) | O(1) | No |
| `insertion_sort.py` | Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| `shell_sort.py` | Shell Sort | O(n log n) | O(n^1.3) | O(n²) | O(1) | No |
| `merge_sort.py` | Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| `quick_sort.py` | Quick Sort | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| `heap_sort.py` | Heap Sort | O(n log n) | O(n log n) | O(n log n) | O(1) | No |
| `counting_sort.py` | Counting Sort | O(n + k) | O(n + k) | O(n + k) | O(k) | Yes |
| `radix_sort.py` | Radix Sort | O(d(n+k)) | O(d(n+k)) | O(d(n+k)) | O(n+k) | Yes |
| `bucket_sort.py` | Bucket Sort | O(n+k) | O(n+k) | O(n²) | O(n+k) | Yes |
| `cocktail_sort.py` | Cocktail Shaker Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| `binary_insertion_sort.py` | Binary Insertion Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| `comb_sort.py` | Comb Sort | O(n) | ~O(n log n) | O(n²) | O(1) | Yes |
| `cycle_sort.py` | Cycle Sort | O(n) | O(n²) | O(n²) | O(1) | No |
| `gnome_sort.py` | Gnome Sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| `stooge_sort.py` | Stooge Sort | O(n^2.7) | O(n^2.7) | O(n^2.7) | O(log n) | Yes |
| `bitonic_sort.py` | Bitonic Sort | O(n log²n) | O(n log²n) | O(n log²n) | O(n) | No |

`d` = number of digits, `k` = size of the key range / number of buckets.

## Usage

```python
from sorting_algorithms import quick_sort, merge_sort

data = [5, 2, 9, 1]
quick_sort(data)
print(data)          # [1, 2, 5, 9]

print(merge_sort([3, 1, 2]))   # [1, 2, 3]
```

Or run any file directly:

```bash
python sorting_algorithms/quick_sort.py
```

## Demo & tests

From the parent folder (`mcp_agent/files`):

```bash
python -m unittest sorting_algorithms.tests -v   # unit tests
python sorting_algorithms/demo.py                 # correctness + stability + benchmark
```

Or from inside the `sorting_algorithms` folder:

```bash
python tests.py     # unit tests
python demo.py      # correctness + stability + benchmark
```

## Notes

- `counting_sort` is only practical for small integer ranges; `radix_sort` works
  with negative integers as well.
- `bucket_sort` expects numeric (usually float) input.
- `bitonic_sort` pads the list internally to a power-of-two size.
- Python's built-in `list.sort()` uses **Timsort**, a hybrid of insertion sort
  and merge sort, and is O(n log n) worst case — prefer it in real code.
