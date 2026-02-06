"""
STRATEGY PATTERN - Sorting Algorithms

This example demonstrates the Strategy pattern with different sorting
algorithms. Each sorting strategy has different performance characteristics,
and the client can switch between them at runtime based on data size,
type, or performance requirements.

This is a textbook Strategy example that also teaches algorithm trade-offs.
"""

from abc import ABC, abstractmethod
from typing import List
import time
import random


# ============================================================
# STRATEGY INTERFACE
# ============================================================

class SortStrategy(ABC):
    """Abstract sorting strategy"""

    @abstractmethod
    def sort(self, data: List) -> List:
        pass

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_complexity(self) -> str:
        """Return Big-O complexity"""
        pass

    @abstractmethod
    def get_best_for(self) -> str:
        """Describe when this algorithm is best"""
        pass


# ============================================================
# CONCRETE STRATEGIES
# ============================================================

class BubbleSortStrategy(SortStrategy):
    """
    Bubble Sort - simplest but slowest.
    Repeatedly swaps adjacent elements if they're in wrong order.
    """

    def sort(self, data: List) -> List:
        arr = data.copy()
        n = len(arr)
        comparisons = 0

        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                comparisons += 1
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break

        print(f"    Comparisons: {comparisons}")
        return arr

    def get_name(self):
        return "Bubble Sort"

    def get_complexity(self):
        return "O(n^2) average/worst, O(n) best"

    def get_best_for(self):
        return "Very small datasets, nearly sorted data, educational purposes"


class SelectionSortStrategy(SortStrategy):
    """
    Selection Sort - finds minimum and places it at the beginning.
    Always makes O(n^2) comparisons regardless of input.
    """

    def sort(self, data: List) -> List:
        arr = data.copy()
        n = len(arr)
        comparisons = 0

        for i in range(n):
            min_idx = i
            for j in range(i + 1, n):
                comparisons += 1
                if arr[j] < arr[min_idx]:
                    min_idx = j
            arr[i], arr[min_idx] = arr[min_idx], arr[i]

        print(f"    Comparisons: {comparisons}")
        return arr

    def get_name(self):
        return "Selection Sort"

    def get_complexity(self):
        return "O(n^2) always"

    def get_best_for(self):
        return "Small datasets, when memory writes are expensive"


class InsertionSortStrategy(SortStrategy):
    """
    Insertion Sort - builds sorted array one element at a time.
    Very efficient for small or nearly sorted datasets.
    """

    def sort(self, data: List) -> List:
        arr = data.copy()
        comparisons = 0

        for i in range(1, len(arr)):
            key = arr[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if arr[j] > key:
                    arr[j + 1] = arr[j]
                    j -= 1
                else:
                    break
            arr[j + 1] = key

        print(f"    Comparisons: {comparisons}")
        return arr

    def get_name(self):
        return "Insertion Sort"

    def get_complexity(self):
        return "O(n^2) average/worst, O(n) best"

    def get_best_for(self):
        return "Small datasets (<50 elements), nearly sorted data, online sorting"


class MergeSortStrategy(SortStrategy):
    """
    Merge Sort - divide and conquer, always O(n log n).
    Stable sort, but uses extra memory.
    """

    def __init__(self):
        self.comparisons = 0

    def sort(self, data: List) -> List:
        self.comparisons = 0
        result = self._merge_sort(data.copy())
        print(f"    Comparisons: {self.comparisons}")
        return result

    def _merge_sort(self, arr: List) -> List:
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left = self._merge_sort(arr[:mid])
        right = self._merge_sort(arr[mid:])
        return self._merge(left, right)

    def _merge(self, left: List, right: List) -> List:
        result = []
        i = j = 0

        while i < len(left) and j < len(right):
            self.comparisons += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

        result.extend(left[i:])
        result.extend(right[j:])
        return result

    def get_name(self):
        return "Merge Sort"

    def get_complexity(self):
        return "O(n log n) always"

    def get_best_for(self):
        return "Large datasets, when stability matters, linked lists"


class QuickSortStrategy(SortStrategy):
    """
    Quick Sort - divide and conquer with partitioning.
    Generally fastest in practice, but O(n^2) worst case.
    """

    def __init__(self):
        self.comparisons = 0

    def sort(self, data: List) -> List:
        self.comparisons = 0
        arr = data.copy()
        self._quicksort(arr, 0, len(arr) - 1)
        print(f"    Comparisons: {self.comparisons}")
        return arr

    def _quicksort(self, arr: List, low: int, high: int):
        if low < high:
            pivot_idx = self._partition(arr, low, high)
            self._quicksort(arr, low, pivot_idx - 1)
            self._quicksort(arr, pivot_idx + 1, high)

    def _partition(self, arr: List, low: int, high: int) -> int:
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            self.comparisons += 1
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def get_name(self):
        return "Quick Sort"

    def get_complexity(self):
        return "O(n log n) average, O(n^2) worst"

    def get_best_for(self):
        return "General purpose, large datasets, in-place sorting needed"


# ============================================================
# CONTEXT - Sorter
# ============================================================

class Sorter:
    """Context class that uses a sorting strategy"""

    def __init__(self, strategy: SortStrategy = None):
        self._strategy = strategy or QuickSortStrategy()

    def set_strategy(self, strategy: SortStrategy):
        self._strategy = strategy
        print(f"\n  Strategy set to: {strategy.get_name()}")

    def sort(self, data: List) -> List:
        print(f"\n  Sorting {len(data)} elements with {self._strategy.get_name()}:")
        print(f"    Complexity: {self._strategy.get_complexity()}")

        start = time.perf_counter()
        result = self._strategy.sort(data)
        elapsed = time.perf_counter() - start

        print(f"    Time: {elapsed:.6f}s")
        return result

    def get_strategy_info(self) -> str:
        return (f"{self._strategy.get_name()}\n"
                f"    Complexity: {self._strategy.get_complexity()}\n"
                f"    Best for: {self._strategy.get_best_for()}")


# ============================================================
# SMART STRATEGY SELECTOR
# ============================================================

class SmartSorter:
    """Automatically selects the best sorting strategy based on data characteristics"""

    @staticmethod
    def select_strategy(data: List) -> SortStrategy:
        n = len(data)

        # Very small dataset - insertion sort is fastest
        if n <= 20:
            print(f"  Auto-selected: Insertion Sort (n={n}, small dataset)")
            return InsertionSortStrategy()

        # Check if nearly sorted
        inversions = sum(1 for i in range(len(data)-1) if data[i] > data[i+1])
        if inversions < n * 0.1:
            print(f"  Auto-selected: Insertion Sort (nearly sorted, {inversions} inversions)")
            return InsertionSortStrategy()

        # Medium dataset
        if n <= 1000:
            print(f"  Auto-selected: Quick Sort (n={n}, medium dataset)")
            return QuickSortStrategy()

        # Large dataset - merge sort for guaranteed O(n log n)
        print(f"  Auto-selected: Merge Sort (n={n}, large dataset)")
        return MergeSortStrategy()


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("   Strategy Pattern - Sorting Algorithms")
    print("=" * 70)

    random.seed(42)

    # Example 1: Compare all strategies on same data
    print("\n" + "=" * 70)
    print("EXAMPLE 1: All Strategies on Same Data")
    print("=" * 70)

    test_data = [64, 34, 25, 12, 22, 11, 90, 45, 78, 33, 55, 17]
    print(f"\n  Input: {test_data}")

    sorter = Sorter()
    strategies = [
        BubbleSortStrategy(),
        SelectionSortStrategy(),
        InsertionSortStrategy(),
        MergeSortStrategy(),
        QuickSortStrategy(),
    ]

    for strategy in strategies:
        sorter.set_strategy(strategy)
        result = sorter.sort(test_data)
        print(f"    Result: {result}")

    # Example 2: Performance comparison
    print("\n\n" + "=" * 70)
    print("EXAMPLE 2: Performance Comparison (500 elements)")
    print("=" * 70)

    large_data = [random.randint(1, 10000) for _ in range(500)]
    results = []

    for strategy in strategies:
        sorter.set_strategy(strategy)
        start = time.perf_counter()
        sorter.sort(large_data)
        elapsed = time.perf_counter() - start
        results.append((strategy.get_name(), elapsed))

    print(f"\n  {'Algorithm':<20} {'Time':>12}")
    print(f"  {'-'*32}")
    for name, elapsed in sorted(results, key=lambda x: x[1]):
        print(f"  {name:<20} {elapsed:>10.6f}s")

    # Example 3: Smart auto-selection
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: Smart Strategy Auto-Selection")
    print("=" * 70)

    # Small dataset
    small = [5, 3, 8, 1, 2]
    strategy = SmartSorter.select_strategy(small)
    sorter.set_strategy(strategy)
    sorter.sort(small)

    # Nearly sorted
    nearly_sorted = list(range(100))
    nearly_sorted[50], nearly_sorted[51] = nearly_sorted[51], nearly_sorted[50]
    strategy = SmartSorter.select_strategy(nearly_sorted)
    sorter.set_strategy(strategy)
    sorter.sort(nearly_sorted)

    # Large random
    large_random = [random.randint(1, 10000) for _ in range(5000)]
    strategy = SmartSorter.select_strategy(large_random)
    sorter.set_strategy(strategy)
    sorter.sort(large_random)

    # Example 4: Runtime strategy switching
    print("\n\n" + "=" * 70)
    print("EXAMPLE 4: Runtime Strategy Switching")
    print("=" * 70)

    sorter = Sorter(BubbleSortStrategy())
    data = [random.randint(1, 100) for _ in range(15)]
    print(f"\n  Data: {data}")

    print("\n  Starting with Bubble Sort:")
    sorter.sort(data)

    print("\n  User switches to Quick Sort:")
    sorter.set_strategy(QuickSortStrategy())
    sorter.sort(data)

    # Algorithm comparison table
    print("\n\n" + "=" * 70)
    print("ALGORITHM COMPARISON")
    print("=" * 70)
    print("""
    +----------------+-----------+-----------+-----------+--------+--------+
    | Algorithm      |   Best    |  Average  |   Worst   | Memory | Stable |
    +----------------+-----------+-----------+-----------+--------+--------+
    | Bubble Sort    |   O(n)    |  O(n^2)   |  O(n^2)   |  O(1)  |  Yes   |
    | Selection Sort |  O(n^2)   |  O(n^2)   |  O(n^2)   |  O(1)  |  No    |
    | Insertion Sort |   O(n)    |  O(n^2)   |  O(n^2)   |  O(1)  |  Yes   |
    | Merge Sort     | O(nlogn)  | O(nlogn)  | O(nlogn)  |  O(n)  |  Yes   |
    | Quick Sort     | O(nlogn)  | O(nlogn)  |  O(n^2)   | O(logn)|  No    |
    +----------------+-----------+-----------+-----------+--------+--------+
    """)

    print("\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. INTERCHANGEABLE ALGORITHMS:
   - Same interface (sort), different implementations
   - Client code doesn't change when algorithm changes
   - Swap strategies at runtime based on requirements

2. SMART SELECTION:
   - SmartSorter picks optimal algorithm based on data
   - Small data -> Insertion Sort (low overhead)
   - Nearly sorted -> Insertion Sort (O(n) best case)
   - Large data -> Merge Sort (guaranteed O(n log n))

3. OPEN/CLOSED PRINCIPLE:
   - Add new algorithms (Heap Sort, Radix Sort) without modifying Sorter
   - Each algorithm is independently testable

4. REAL-WORLD EXAMPLES:
   - Python's sorted() uses Timsort (hybrid of merge + insertion)
   - Database query optimizers choose between sort strategies
   - Java's Arrays.sort() switches between algorithms based on size
   - V8 engine switches sort algorithms based on array length
""")
