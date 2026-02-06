"""
ITERATOR PATTERN - Advanced Examples

This file demonstrates advanced iterator concepts:
- Lazy evaluation
- Infinite sequences
- Chained iterators
- Filtering and transformation
- Paging/batching
"""

import time


# ============================================================
# LAZY EVALUATION ITERATOR
# ============================================================

class LazyFileReader:
    """Iterator that reads file line-by-line (lazy loading)"""
    def __init__(self, filename):
        self.filename = filename
        self._file = None

    def __iter__(self):
        # Open file only when iteration starts
        self._file = open(self.filename, 'r')
        return self

    def __next__(self):
        line = self._file.readline()
        if not line:
            self._file.close()
            raise StopIteration
        return line.rstrip('\n')


# ============================================================
# BATCHING ITERATOR
# ============================================================

class BatchIterator:
    """Iterator that yields items in batches"""
    def __init__(self, iterable, batch_size):
        self.iterator = iter(iterable)
        self.batch_size = batch_size

    def __iter__(self):
        return self

    def __next__(self):
        batch = []
        try:
            for _ in range(self.batch_size):
                batch.append(next(self.iterator))
        except StopIteration:
            if not batch:
                raise
        return batch


# ============================================================
# FILTERING ITERATOR
# ============================================================

class FilterIterator:
    """Iterator that filters items based on a predicate"""
    def __init__(self, iterable, predicate):
        self.iterator = iter(iterable)
        self.predicate = predicate

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            item = next(self.iterator)
            if self.predicate(item):
                return item


# ============================================================
# TRANSFORMING ITERATOR
# ============================================================

class MapIterator:
    """Iterator that transforms items"""
    def __init__(self, iterable, transform_func):
        self.iterator = iter(iterable)
        self.transform = transform_func

    def __iter__(self):
        return self

    def __next__(self):
        return self.transform(next(self.iterator))


# ============================================================
# CHAINING ITERATORS
# ============================================================

class ChainIterator:
    """Iterator that chains multiple iterables"""
    def __init__(self, *iterables):
        self.iterables = iterables
        self.current_index = 0
        self.current_iterator = iter(iterables[0]) if iterables else iter([])

    def __iter__(self):
        return self

    def __next__(self):
        while True:
            try:
                return next(self.current_iterator)
            except StopIteration:
                self.current_index += 1
                if self.current_index >= len(self.iterables):
                    raise
                self.current_iterator = iter(self.iterables[self.current_index])


# ============================================================
# PEEKING ITERATOR
# ============================================================

class PeekableIterator:
    """Iterator that allows peeking at the next item without consuming it"""
    def __init__(self, iterable):
        self.iterator = iter(iterable)
        self._next = None
        self._has_next = True
        self._advance()

    def _advance(self):
        try:
            self._next = next(self.iterator)
        except StopIteration:
            self._has_next = False
            self._next = None

    def peek(self):
        """Look at next item without consuming it"""
        if not self._has_next:
            raise StopIteration("No more items to peek")
        return self._next

    def has_next(self):
        return self._has_next

    def __iter__(self):
        return self

    def __next__(self):
        if not self._has_next:
            raise StopIteration
        result = self._next
        self._advance()
        return result


# ============================================================
# SLIDING WINDOW ITERATOR
# ============================================================

class SlidingWindowIterator:
    """Iterator that yields sliding windows of items"""
    def __init__(self, iterable, window_size):
        self.iterator = iter(iterable)
        self.window_size = window_size
        self.window = []
        # Fill initial window
        try:
            for _ in range(window_size):
                self.window.append(next(self.iterator))
        except StopIteration:
            pass

    def __iter__(self):
        return self

    def __next__(self):
        if len(self.window) < self.window_size:
            raise StopIteration

        result = list(self.window)

        # Slide window
        try:
            self.window.pop(0)
            self.window.append(next(self.iterator))
        except StopIteration:
            self.window.pop(0)

        return result


# ============================================================
# GENERATOR-BASED VERSIONS (More Pythonic)
# ============================================================

def batch_generator(iterable, batch_size):
    """Generator version of BatchIterator"""
    iterator = iter(iterable)
    while True:
        batch = []
        try:
            for _ in range(batch_size):
                batch.append(next(iterator))
        except StopIteration:
            if batch:
                yield batch
            break
        yield batch


def sliding_window_generator(iterable, window_size):
    """Generator version of sliding window"""
    iterator = iter(iterable)
    window = []

    # Fill initial window
    for _ in range(window_size):
        try:
            window.append(next(iterator))
        except StopIteration:
            return

    yield list(window)

    # Slide window
    for item in iterator:
        window.pop(0)
        window.append(item)
        yield list(window)


def paginate_generator(iterable, page_size):
    """Paginate items (similar to database pagination)"""
    page_num = 1
    for batch in batch_generator(iterable, page_size):
        yield {
            'page': page_num,
            'items': batch,
            'count': len(batch)
        }
        page_num += 1


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("         Iterator Pattern - Advanced Examples")
    print("="*60)

    # Example 1: Batching
    print("\n1. BATCHING ITERATOR")
    print("-" * 60)
    numbers = range(1, 16)  # 1 to 15
    print(f"Original: {list(numbers)}")
    print("\nBatches of 4:")
    for batch in BatchIterator(range(1, 16), 4):
        print(f"  Batch: {batch}")

    # Example 2: Filtering
    print("\n\n2. FILTERING ITERATOR")
    print("-" * 60)
    numbers = range(1, 21)
    print(f"Original: {list(numbers)}")

    print("\nEven numbers only:")
    evens = list(FilterIterator(numbers, lambda x: x % 2 == 0))
    print(f"  {evens}")

    print("\nNumbers > 10:")
    greater = list(FilterIterator(range(1, 21), lambda x: x > 10))
    print(f"  {greater}")

    # Example 3: Transforming
    print("\n\n3. TRANSFORMING ITERATOR (Map)")
    print("-" * 60)
    numbers = [1, 2, 3, 4, 5]
    print(f"Original: {numbers}")

    print("\nSquared:")
    squared = list(MapIterator(numbers, lambda x: x ** 2))
    print(f"  {squared}")

    print("\nDoubled:")
    doubled = list(MapIterator(numbers, lambda x: x * 2))
    print(f"  {doubled}")

    # Example 4: Chaining
    print("\n\n4. CHAINING ITERATORS")
    print("-" * 60)
    list1 = [1, 2, 3]
    list2 = ['a', 'b', 'c']
    list3 = [10, 20]

    print(f"List 1: {list1}")
    print(f"List 2: {list2}")
    print(f"List 3: {list3}")

    print("\nChained:")
    chained = list(ChainIterator(list1, list2, list3))
    print(f"  {chained}")

    # Example 5: Peeking
    print("\n\n5. PEEKABLE ITERATOR")
    print("-" * 60)
    data = [10, 20, 30, 40]
    peekable = PeekableIterator(data)

    print(f"Original: {data}\n")
    print(f"Peek at first: {peekable.peek()}")
    print(f"Peek again: {peekable.peek()} (same item)")
    print(f"Next: {next(peekable)} (consumed)")
    print(f"Peek at next: {peekable.peek()}")
    print(f"Next: {next(peekable)}")

    # Example 6: Sliding Window
    print("\n\n6. SLIDING WINDOW ITERATOR")
    print("-" * 60)
    data = [1, 2, 3, 4, 5, 6, 7]
    print(f"Original: {data}")
    print("\nSliding window (size 3):")

    for window in SlidingWindowIterator(data, 3):
        print(f"  {window}")

    # Example 7: Generator-based batching (more Pythonic)
    print("\n\n7. GENERATOR-BASED BATCHING")
    print("-" * 60)
    print("Batches of 5:")
    for batch in batch_generator(range(1, 18), 5):
        print(f"  {batch}")

    # Example 8: Sliding window generator
    print("\n\n8. SLIDING WINDOW GENERATOR")
    print("-" * 60)
    text = "ABCDEFG"
    print(f"Text: {text}")
    print("\nSliding window (size 3):")
    for window in sliding_window_generator(text, 3):
        print(f"  {''.join(window)}")

    # Example 9: Pagination
    print("\n\n9. PAGINATION")
    print("-" * 60)
    items = [f"Item {i}" for i in range(1, 26)]
    print(f"Total items: {len(items)}\n")

    for page_data in paginate_generator(items, 7):
        print(f"Page {page_data['page']} ({page_data['count']} items):")
        print(f"  {', '.join(page_data['items'])}")

    # Example 10: Combining iterators
    print("\n\n10. COMBINING ITERATORS (Filter + Map + Batch)")
    print("-" * 60)
    numbers = range(1, 21)

    # Chain operations: Filter evens → Square them → Batch by 3
    evens = FilterIterator(numbers, lambda x: x % 2 == 0)
    squared = MapIterator(evens, lambda x: x ** 2)
    batched = BatchIterator(squared, 3)

    print("Even numbers → Squared → Batched:")
    for batch in batched:
        print(f"  {batch}")

    print("\n\n" + "="*60)
    print("🔑 KEY CONCEPTS:")
    print("="*60)
    print("""
1. LAZY EVALUATION:
   ✓ Items computed only when needed
   ✓ Memory efficient (doesn't load all data at once)
   ✓ Works with infinite sequences

2. COMPOSABILITY:
   ✓ Chain iterators together
   ✓ Filter → Map → Batch
   ✓ Build complex operations from simple ones

3. SINGLE-PASS vs MULTI-PASS:
   ✓ Iterator: single-pass (one-time use)
   ✓ Iterable: multi-pass (can create multiple iterators)

4. PEEKING:
   ✓ Look ahead without consuming
   ✓ Useful for parsing, decision making

5. WINDOWING:
   ✓ Process data in overlapping windows
   ✓ Useful for time-series, moving averages

6. BATCHING:
   ✓ Process items in groups
   ✓ Useful for database operations, API calls
""")

    print("\n" + "="*60)
    print("💡 REAL-WORLD USES:")
    print("="*60)
    print("""
- Database result sets (lazy loading, pagination)
- File processing (line-by-line, memory efficient)
- API responses (batch processing, rate limiting)
- Data pipelines (filter → transform → aggregate)
- Machine learning (batch training, data augmentation)
- Stream processing (sliding windows, time series)
""")
