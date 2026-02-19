"""
Sorting Assignment Starter Code
Implement five sorting algorithms and benchmark their performance.
"""

import json
import time
import tracemalloc
import csv  # (not used in this JSON-based starter, but safe to keep if course expects it)


# ============================================================================
# PART 1: SORTING IMPLEMENTATIONS
# ============================================================================

def bubble_sort(arr):
    """
    Bubble sort (stable).
    Time: O(n^2), Space: O(1) extra (not counting the copied list).
    """
    arr = arr.copy()
    n = len(arr)

    for i in range(n):
        # small optimization: if no swaps, list is already sorted
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

    return arr


def selection_sort(arr):
    """
    Selection sort (typically unstable).
    Time: O(n^2), Space: O(1) extra (not counting the copied list).
    """
    arr = arr.copy()
    n = len(arr)

    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap min into place
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


def insertion_sort(arr):
    """
    Insertion sort (stable).
    Time: O(n^2) worst, O(n) best on nearly-sorted data, Space: O(1) extra.
    """
    arr = arr.copy()

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr


def merge_sort(arr):
    """
    Merge sort (stable in this implementation).
    Time: O(n log n), Space: O(n)
    """
    arr = arr.copy()
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)


def merge(left, right):
    """
    Merge two sorted lists into one sorted list (stable merge).
    """
    result = []
    i = j = 0

    # Use <= so equal elements come from the left first (stability)
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ============================================================================
# PART 2: STABILITY DEMONSTRATION
# ============================================================================

def demonstrate_stability():
    """
    Demonstrate stability using product dictionaries.
    Stable means: for equal prices, original order (index) stays the same.
    """

    # This dataset is designed to expose instability in selection sort.
    # Prices: 2, 2, 1
    # If unstable, the first "2" and second "2" can swap relative order.
    products = [
        {"name": "A", "price": 2, "index": 0},
        {"name": "B", "price": 2, "index": 1},
        {"name": "C", "price": 1, "index": 2},
    ]

    def is_stable(sorted_products):
        # For each price, indexes should remain increasing if stable
        groups = {}
        for p in sorted_products:
            groups.setdefault(p["price"], []).append(p["index"])
        return all(idxs == sorted(idxs) for idxs in groups.values())

    # ---- Sort implementations for products (sort by "price") ----

    def bubble_sort_products(items):
        items = items.copy()
        n = len(items)
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if items[j]["price"] > items[j + 1]["price"]:
                    items[j], items[j + 1] = items[j + 1], items[j]
                    swapped = True
            if not swapped:
                break
        return items

    def selection_sort_products(items):
        items = items.copy()
        n = len(items)
        for i in range(n):
            min_index = i
            for j in range(i + 1, n):
                if items[j]["price"] < items[min_index]["price"]:
                    min_index = j
            items[i], items[min_index] = items[min_index], items[i]
        return items

    def insertion_sort_products(items):
        items = items.copy()
        for i in range(1, len(items)):
            key_item = items[i]
            j = i - 1
            while j >= 0 and items[j]["price"] > key_item["price"]:
                items[j + 1] = items[j]
                j -= 1
            items[j + 1] = key_item
        return items

    def merge_sort_products(items):
        items = items.copy()
        if len(items) <= 1:
            return items
        mid = len(items) // 2
        left = merge_sort_products(items[:mid])
        right = merge_sort_products(items[mid:])
        return merge_products(left, right)

    def merge_products(left, right):
        result = []
        i = j = 0
        while i < len(left) and j < len(right):
            # <= keeps stability
            if left[i]["price"] <= right[j]["price"]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        result.extend(left[i:])
        result.extend(right[j:])
        return result

    results = {}
    results["bubble_sort"] = "Stable" if is_stable(bubble_sort_products(products)) else "Unstable"
    results["selection_sort"] = "Stable" if is_stable(selection_sort_products(products)) else "Unstable"
    results["insertion_sort"] = "Stable" if is_stable(insertion_sort_products(products)) else "Unstable"
    results["merge_sort"] = "Stable" if is_stable(merge_sort_products(products)) else "Unstable"

    return results



# ============================================================================
# PART 3: PERFORMANCE BENCHMARKING
# ============================================================================

def load_dataset(filename):
    """Load a dataset from JSON file."""
    with open(f"datasets/{filename}", "r") as f:
        return json.load(f)


def load_test_cases():
    """Load test cases for validation."""
    with open("datasets/test_cases.json", "r") as f:
        return json.load(f)


def test_sorting_correctness():
    """Test that sorting functions work correctly on small test cases."""
    print("=" * 70)
    print("TESTING SORTING CORRECTNESS")
    print("=" * 70 + "\n")

    test_cases = load_test_cases()

    test_names = ["small_random", "small_sorted", "small_reverse", "small_duplicates"]
    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }

    for test_name in test_names:
        print(f"Test: {test_name}")
        print(f"  Input:    {test_cases[test_name]}")
        print(f"  Expected: {test_cases['expected_sorted'][test_name]}")
        print()

        for algo_name, algo_func in algorithms.items():
            try:
                result = algo_func(test_cases[test_name].copy())
                expected = test_cases['expected_sorted'][test_name]
                status = "✓ PASS" if result == expected else "✗ FAIL"
                print(f"    {algo_name:20s}: {result} {status}")
            except Exception as e:
                print(f"    {algo_name:20s}: ERROR - {str(e)}")

        print()


def benchmark_algorithm(sort_func, data):
    """
    Benchmark a sorting algorithm on given data.

    Args:
        sort_func: The sorting function to test
        data: The dataset to sort (will be copied so original isn't modified)

    Returns:
        tuple: (execution_time_ms, peak_memory_kb)
    """
    data_copy = data.copy()

    tracemalloc.start()

    start_time = time.perf_counter()
    sort_func(data_copy)
    end_time = time.perf_counter()

    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    execution_time_ms = (end_time - start_time) * 1000
    peak_memory_kb = peak / 1024

    return execution_time_ms, peak_memory_kb


def benchmark_all_datasets():
    """Benchmark all sorting algorithms on all datasets."""
    print("\n" + "=" * 70)
    print("BENCHMARKING SORTING ALGORITHMS")
    print("=" * 70 + "\n")

    datasets = {
        "orders.json": ("Order Processing Queue", 50000, 5000),
        "products.json": ("Product Catalog", 100000, 5000),
        "inventory.json": ("Inventory Reconciliation", 25000, 5000),
        "activity_log.json": ("Customer Activity Log", 75000, 5000)
    }

    algorithms = {
        "Bubble Sort": bubble_sort,
        "Selection Sort": selection_sort,
        "Insertion Sort": insertion_sort,
        "Merge Sort": merge_sort
    }

    for filename, (description, full_size, sample_size) in datasets.items():
        print(f"Dataset: {description} ({sample_size:,} element sample)")
        print("-" * 70)

        data = load_dataset(filename)
        data_sample = data[:sample_size]

        for algo_name, algo_func in algorithms.items():
            try:
                exec_time, memory = benchmark_algorithm(algo_func, data_sample)
                print(f"  {algo_name:20s}: {exec_time:8.2f} ms | {memory:8.2f} KB")
            except Exception as e:
                print(f"  {algo_name:20s}: ERROR - {str(e)}")

        print()


def analyze_stability():
    """Test and display which algorithms are stable."""
    print("=" * 70)
    print("STABILITY ANALYSIS")
    print("=" * 70 + "\n")

    print("Testing which algorithms preserve order of equal elements...\n")

    results = demonstrate_stability()

    for algo_name, stability in results.items():
        print(f"  {algo_name:20s}: {stability}")

    print()


if __name__ == "__main__":
    print("SORTING ASSIGNMENT - STARTER CODE")
    print("Implement the sorting functions above, then run tests.\n")

    # Uncomment these as you complete each part:

    # test_sorting_correctness()
    benchmark_all_datasets()
    # analyze_stability()

    print("\n⚠ Uncomment the test functions in the main block to run benchmarks!")

