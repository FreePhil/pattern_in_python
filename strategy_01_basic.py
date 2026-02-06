"""
Strategy Pattern - Basic Example: Sorting Strategies

The Strategy pattern defines a family of algorithms, encapsulates each one,
and makes them interchangeable. Strategy lets the algorithm vary independently
from clients that use it.

This example demonstrates different sorting strategies that can be swapped at runtime.
"""

from abc import ABC, abstractmethod
from typing import List
import time


# Strategy Interface
class SortStrategy(ABC):
    """Abstract base class for all sorting strategies."""

    @abstractmethod
    def sort(self, data: List[int]) -> List[int]:
        """Sort the data and return the sorted list."""
        pass

    @abstractmethod
    def get_name(self) -> str:
        """Return the name of the sorting algorithm."""
        pass


# Concrete Strategy 1: Bubble Sort
class BubbleSortStrategy(SortStrategy):
    """Implements bubble sort algorithm."""

    def sort(self, data: List[int]) -> List[int]:
        """
        Bubble sort implementation.
        Time Complexity: O(n^2)
        Space Complexity: O(1)
        """
        arr = data.copy()  # Don't modify original
        n = len(arr)

        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True

            # Optimization: if no swaps occurred, array is sorted
            if not swapped:
                break

        return arr

    def get_name(self) -> str:
        return "Bubble Sort"


# Concrete Strategy 2: Quick Sort
class QuickSortStrategy(SortStrategy):
    """Implements quick sort algorithm."""

    def sort(self, data: List[int]) -> List[int]:
        """
        Quick sort implementation.
        Time Complexity: O(n log n) average, O(n^2) worst case
        Space Complexity: O(log n)
        """
        arr = data.copy()
        self._quick_sort(arr, 0, len(arr) - 1)
        return arr

    def _quick_sort(self, arr: List[int], low: int, high: int) -> None:
        """Helper method for recursive quick sort."""
        if low < high:
            pivot_index = self._partition(arr, low, high)
            self._quick_sort(arr, low, pivot_index - 1)
            self._quick_sort(arr, pivot_index + 1, high)

    def _partition(self, arr: List[int], low: int, high: int) -> int:
        """Partition the array around a pivot element."""
        pivot = arr[high]
        i = low - 1

        for j in range(low, high):
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]

        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        return i + 1

    def get_name(self) -> str:
        return "Quick Sort"


# Concrete Strategy 3: Merge Sort
class MergeSortStrategy(SortStrategy):
    """Implements merge sort algorithm."""

    def sort(self, data: List[int]) -> List[int]:
        """
        Merge sort implementation.
        Time Complexity: O(n log n)
        Space Complexity: O(n)
        """
        arr = data.copy()
        if len(arr) <= 1:
            return arr

        return self._merge_sort(arr)

    def _merge_sort(self, arr: List[int]) -> List[int]:
        """Helper method for recursive merge sort."""
        if len(arr) <= 1:
            return arr

        mid = len(arr) // 2
        left = self._merge_sort(arr[:mid])
        right = self._merge_sort(arr[mid:])

        return self._merge(left, right)

    def _merge(self, left: List[int], right: List[int]) -> List[int]:
        """Merge two sorted arrays."""
        result = []
        i = j = 0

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

    def get_name(self) -> str:
        return "Merge Sort"


# Context Class
class DataSorter:
    """
    Context class that uses a SortStrategy to sort data.
    This class maintains a reference to a Strategy object and delegates
    the sorting work to it.
    """

    def __init__(self, strategy: SortStrategy = None):
        """Initialize with an optional strategy."""
        self._strategy = strategy or QuickSortStrategy()

    def set_strategy(self, strategy: SortStrategy) -> None:
        """Change the sorting strategy at runtime."""
        self._strategy = strategy
        print(f"Strategy changed to: {strategy.get_name()}")

    def sort_data(self, data: List[int]) -> List[int]:
        """Sort data using the current strategy."""
        print(f"Sorting with {self._strategy.get_name()}...")
        start_time = time.time()
        result = self._strategy.sort(data)
        elapsed = time.time() - start_time
        print(f"Sorted in {elapsed:.6f} seconds")
        return result


# WITHOUT Strategy Pattern - Using if/else (BAD APPROACH)
class MonolithicSorter:
    """
    Example of how NOT to do it - using conditional logic.
    This approach violates the Open/Closed Principle and makes code hard to maintain.
    """

    def sort(self, data: List[int], algorithm: str) -> List[int]:
        """Sort using specified algorithm string."""
        if algorithm == "bubble":
            # Bubble sort code duplicated here
            arr = data.copy()
            n = len(arr)
            for i in range(n):
                for j in range(0, n - i - 1):
                    if arr[j] > arr[j + 1]:
                        arr[j], arr[j + 1] = arr[j + 1], arr[j]
            return arr

        elif algorithm == "quick":
            # Quick sort code here
            # ... more code
            return sorted(data)  # Simplified

        elif algorithm == "merge":
            # Merge sort code here
            # ... more code
            return sorted(data)  # Simplified

        else:
            raise ValueError(f"Unknown algorithm: {algorithm}")

        # Problems with this approach:
        # 1. Violates Open/Closed Principle (must modify class to add new algorithms)
        # 2. Hard to test individual algorithms
        # 3. Code duplication if same algorithm needed elsewhere
        # 4. Long method with complex conditionals
        # 5. Tight coupling between sorter and algorithm implementations


def demonstrate_strategy_pattern():
    """Demonstrate the Strategy pattern with different sorting algorithms."""

    print("=" * 70)
    print("STRATEGY PATTERN DEMONSTRATION - SORTING ALGORITHMS")
    print("=" * 70)

    # Test data
    small_data = [64, 34, 25, 12, 22, 11, 90, 88, 45, 50]
    print(f"\nOriginal data: {small_data}")

    # Create context with default strategy
    sorter = DataSorter()

    # Use different strategies
    print("\n" + "-" * 70)
    print("1. Using Bubble Sort Strategy")
    print("-" * 70)
    sorter.set_strategy(BubbleSortStrategy())
    result1 = sorter.sort_data(small_data)
    print(f"Result: {result1}")

    print("\n" + "-" * 70)
    print("2. Using Quick Sort Strategy")
    print("-" * 70)
    sorter.set_strategy(QuickSortStrategy())
    result2 = sorter.sort_data(small_data)
    print(f"Result: {result2}")

    print("\n" + "-" * 70)
    print("3. Using Merge Sort Strategy")
    print("-" * 70)
    sorter.set_strategy(MergeSortStrategy())
    result3 = sorter.sort_data(small_data)
    print(f"Result: {result3}")

    # Demonstrate runtime strategy selection based on data size
    print("\n" + "=" * 70)
    print("RUNTIME STRATEGY SELECTION BASED ON DATA SIZE")
    print("=" * 70)

    def choose_strategy_by_size(data: List[int]) -> SortStrategy:
        """Choose optimal sorting strategy based on data size."""
        size = len(data)
        if size < 10:
            return BubbleSortStrategy()  # Simple for small datasets
        elif size < 1000:
            return QuickSortStrategy()   # Fast for medium datasets
        else:
            return MergeSortStrategy()   # Consistent for large datasets

    datasets = [
        ([5, 2, 8, 1, 9], "Very small dataset (5 elements)"),
        ([64, 34, 25, 12, 22, 11, 90, 88, 45, 50, 23, 67, 43, 89], "Medium dataset (14 elements)"),
    ]

    for data, description in datasets:
        print(f"\n{description}")
        print(f"Data: {data}")
        strategy = choose_strategy_by_size(data)
        sorter.set_strategy(strategy)
        result = sorter.sort_data(data)
        print(f"Result: {result}")

    # Show benefits over if/else approach
    print("\n" + "=" * 70)
    print("COMPARISON: Strategy Pattern vs If/Else Approach")
    print("=" * 70)
    print("\nStrategy Pattern Benefits:")
    print("  - Each algorithm is encapsulated in its own class")
    print("  - Easy to add new algorithms without modifying existing code")
    print("  - Algorithms can be tested independently")
    print("  - Strategy can be changed at runtime")
    print("  - Eliminates complex conditional logic")
    print("  - Follows Open/Closed Principle")

    print("\nIf/Else Approach Problems:")
    print("  - All algorithms in one class (violates Single Responsibility)")
    print("  - Must modify class to add new algorithms (violates Open/Closed)")
    print("  - Code duplication if algorithm needed elsewhere")
    print("  - Complex conditionals make code hard to maintain")
    print("  - Difficult to test individual algorithms")


def demonstrate_strategy_factory():
    """Demonstrate using a factory to create strategies."""

    print("\n" + "=" * 70)
    print("STRATEGY FACTORY PATTERN")
    print("=" * 70)

    class SortStrategyFactory:
        """Factory for creating sort strategies."""

        @staticmethod
        def create_strategy(name: str) -> SortStrategy:
            """Create a strategy based on name."""
            strategies = {
                'bubble': BubbleSortStrategy(),
                'quick': QuickSortStrategy(),
                'merge': MergeSortStrategy(),
            }

            strategy = strategies.get(name.lower())
            if not strategy:
                raise ValueError(f"Unknown strategy: {name}")
            return strategy

    # Use factory to create strategies
    data = [5, 2, 8, 1, 9, 3, 7]
    print(f"\nData to sort: {data}")

    sorter = DataSorter()

    for strategy_name in ['bubble', 'quick', 'merge']:
        print(f"\n{strategy_name.upper()}:")
        strategy = SortStrategyFactory.create_strategy(strategy_name)
        sorter.set_strategy(strategy)
        result = sorter.sort_data(data)
        print(f"Result: {result}")


if __name__ == "__main__":
    demonstrate_strategy_pattern()
    demonstrate_strategy_factory()

    print("\n" + "=" * 70)
    print("KEY TAKEAWAYS")
    print("=" * 70)
    print("""
1. Strategy pattern enables selecting algorithms at runtime
2. Each algorithm is encapsulated in its own class
3. Context delegates work to the strategy object
4. New strategies can be added without modifying existing code
5. Eliminates complex conditional logic (if/else chains)
6. Promotes code reuse and testability
7. Follows Open/Closed Principle (open for extension, closed for modification)
    """)
