# Iterator Pattern Tutorial

## What is the Iterator Pattern?

The **Iterator Pattern** provides a way to access elements of a collection sequentially without exposing the collection's underlying representation (array, linked list, tree, etc.).

### Real-World Analogy
Think of a TV remote's channel button. You can go through channels one by one without knowing how channels are stored internally. The remote provides "next()" and "previous()" operations regardless of whether channels are stored in an array, database, or streamed from the internet.

---

## When to Use the Iterator Pattern?

Use the Iterator Pattern when:

1. ✅ You want to access a collection's contents without exposing its internal structure
2. ✅ You need to support multiple simultaneous traversals of the same collection
3. ✅ You want to provide a uniform interface for traversing different collections
4. ✅ You need different ways to traverse the same collection (forward, reverse, filtered, etc.)
5. ✅ You want to separate traversal logic from the collection itself

---

## Tutorial Files (Run in Order)

### 1. `iterator_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

Basic book collection with simple iterator.

```bash
python iterator_01_basic.py
```

**What you'll learn:**
- Iterator and Collection interfaces
- Basic iteration mechanism
- Multiple independent iterators
- Separation of concerns

---

### 2. `iterator_02_collections.py`
**Difficulty:** ⭐⭐ Intermediate

Different collection types (Array, LinkedList, Tree) with uniform iteration.

```bash
python iterator_02_collections.py
```

**What you'll learn:**
- Same iterator interface for different collections
- Array, LinkedList, and Tree iterators
- Uniform access principle
- Encapsulation of data structures

---

### 3. `iterator_03_python.py`
**Difficulty:** ⭐⭐ Intermediate

Python's built-in iterator protocol with `__iter__()` and `__next__()`.

```bash
python iterator_03_python.py
```

**What you'll learn:**
- Python's iterator protocol
- `for` loop mechanics
- Generators (Pythonic way!)
- Built-in iteration tools

---

### 4. `iterator_04_advanced.py`
**Difficulty:** ⭐⭐⭐ Advanced

Advanced iterators: lazy evaluation, filtering, batching, windowing.

```bash
python iterator_04_advanced.py
```

**What you'll learn:**
- Lazy evaluation for memory efficiency
- Filtering and transforming iterators
- Batching and pagination
- Sliding windows
- Chaining iterators

---

### 5. `iterator_05_exercise.py` - PRACTICE
**Difficulty:** ⭐⭐ Intermediate

Build a music streaming playlist with multiple playback modes.

```bash
python iterator_05_exercise.py
```

**What you'll learn:**
- Sequential, shuffle, and repeat modes
- Filtered iteration
- Real-world application
- Solution included!

---

## Iterator Pattern Structure

```
┌──────────────┐
│  Collection  │
│  (Iterable)  │──┐
└──────────────┘  │ creates
                  │
                  ▼
            ┌──────────┐
            │ Iterator │
            └──────────┘
            │ has_next()│
            │ next()    │
            └──────────┘

Client uses Iterator interface
to traverse Collection
```

---

## Key Components

### 1. **Iterator Interface**
Defines methods for traversing a collection.

```python
class Iterator:
    def has_next(self):
        """Returns True if more elements exist"""
        pass

    def next(self):
        """Returns the next element"""
        pass
```

### 2. **Concrete Iterator**
Implements traversal for a specific collection.

```python
class BookIterator(Iterator):
    def __init__(self, books):
        self._books = books
        self._position = 0

    def has_next(self):
        return self._position < len(self._books)

    def next(self):
        if not self.has_next():
            raise StopIteration
        book = self._books[self._position]
        self._position += 1
        return book
```

### 3. **Collection (Aggregate)**
Provides a method to create an iterator.

```python
class BookCollection:
    def __init__(self):
        self._books = []

    def add_book(self, book):
        self._books.append(book)

    def create_iterator(self):
        return BookIterator(self._books)
```

### 4. **Client**
Uses the iterator to traverse the collection.

```python
collection = BookCollection()
collection.add_book("1984")
collection.add_book("Brave New World")

iterator = collection.create_iterator()
while iterator.has_next():
    print(iterator.next())
```

---

## Python's Iterator Protocol

Python has built-in support for iterators:

### Protocol Methods

```python
class MyIterator:
    def __iter__(self):
        """Returns the iterator object (usually self)"""
        return self

    def __next__(self):
        """Returns the next item or raises StopIteration"""
        if no_more_items:
            raise StopIteration
        return next_item
```

### Using Python Iterators

```python
# Create iterable
numbers = [1, 2, 3, 4, 5]

# Get iterator
iterator = iter(numbers)  # Calls __iter__()

# Get items
print(next(iterator))  # Calls __next__() → 1
print(next(iterator))  # Calls __next__() → 2

# For loop uses iterator protocol automatically
for num in numbers:  # Calls __iter__() then __next__()
    print(num)
```

---

## Generators: The Pythonic Way

Instead of creating iterator classes, use **generators**:

### Iterator Class (Verbose)

```python
class CountdownIterator:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1
```

### Generator Function (Pythonic)

```python
def countdown(start):
    while start > 0:
        yield start
        start -= 1

# Usage is identical
for num in countdown(5):
    print(num)
```

**Benefits:**
- ✅ Simpler syntax
- ✅ Less boilerplate
- ✅ Automatic state management
- ✅ Memory efficient (lazy evaluation)

---

## Common Iterator Types

### 1. **Sequential Iterator**
Traverse in order (forward).

```python
for item in collection:
    print(item)
```

### 2. **Reverse Iterator**
Traverse in reverse order.

```python
for item in reversed(collection):
    print(item)
```

### 3. **Filtered Iterator**
Only return items matching a condition.

```python
def filtered(iterable, predicate):
    for item in iterable:
        if predicate(item):
            yield item

# Usage
for even in filtered(numbers, lambda x: x % 2 == 0):
    print(even)
```

### 4. **Transforming Iterator**
Transform items during iteration.

```python
def mapped(iterable, transform):
    for item in iterable:
        yield transform(item)

# Usage
for squared in mapped(numbers, lambda x: x ** 2):
    print(squared)
```

### 5. **Batching Iterator**
Return items in batches.

```python
def batched(iterable, batch_size):
    iterator = iter(iterable)
    while True:
        batch = []
        for _ in range(batch_size):
            try:
                batch.append(next(iterator))
            except StopIteration:
                if batch:
                    yield batch
                return
        yield batch
```

### 6. **Infinite Iterator**
Never stops (must manually break).

```python
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

# Use with limit
fib = fibonacci()
for i in range(10):
    print(next(fib))
```

---

## Benefits of Iterator Pattern

### ✅ Encapsulation
Collection's internal structure is hidden.

### ✅ Uniform Interface
Same iteration code for different collections.

### ✅ Multiple Iterators
Multiple simultaneous traversals.

### ✅ Single Responsibility
- Collection: store data
- Iterator: traverse data

### ✅ Different Traversal Methods
Forward, reverse, filtered, random, etc.

### ✅ Lazy Evaluation
Items computed only when needed (memory efficient).

---

## Iterator vs Iterable

### Iterable
An object that can return an iterator.
- Has `__iter__()` method
- Can be used in `for` loops
- Can create multiple iterators

```python
# List is iterable
numbers = [1, 2, 3]
iter1 = iter(numbers)
iter2 = iter(numbers)  # New iterator
```

### Iterator
An object that produces items one at a time.
- Has `__iter__()` and `__next__()` methods
- Single-use (one-time traversal)
- Maintains traversal state

```python
# Iterator is used once
iterator = iter([1, 2, 3])
list(iterator)  # [1, 2, 3]
list(iterator)  # [] (exhausted!)
```

---

## Python's Built-in Iteration Tools

### `iter()` - Get Iterator
```python
iterator = iter([1, 2, 3])
```

### `next()` - Get Next Item
```python
next(iterator)  # 1
next(iterator)  # 2
```

### `reversed()` - Reverse Iteration
```python
for item in reversed([1, 2, 3]):
    print(item)  # 3, 2, 1
```

### `enumerate()` - Add Index
```python
for i, item in enumerate(['a', 'b', 'c']):
    print(f"{i}: {item}")  # 0: a, 1: b, 2: c
```

### `zip()` - Parallel Iteration
```python
for x, y in zip([1, 2, 3], ['a', 'b', 'c']):
    print(f"{x} → {y}")  # 1 → a, 2 → b, 3 → c
```

### `filter()` - Filtered Iteration
```python
evens = filter(lambda x: x % 2 == 0, [1, 2, 3, 4])
```

### `map()` - Transforming Iteration
```python
squared = map(lambda x: x ** 2, [1, 2, 3, 4])
```

---

## Real-World Applications

### 1. **Database Result Sets**
```python
# Iterate through database rows without loading all into memory
for row in cursor.execute("SELECT * FROM users"):
    process(row)
```

### 2. **File Processing**
```python
# Read file line-by-line (lazy)
with open('large_file.txt') as f:
    for line in f:  # Doesn't load entire file!
        process(line)
```

### 3. **API Pagination**
```python
def fetch_pages(api_url):
    page = 1
    while True:
        response = fetch(f"{api_url}?page={page}")
        if not response.data:
            break
        yield from response.data
        page += 1
```

### 4. **Stream Processing**
```python
# Process data stream
for data in stream:
    if is_valid(data):
        transform(data)
        save(data)
```

### 5. **Tree/Graph Traversal**
```python
# Different traversal methods
for node in tree.inorder_iterator():
    print(node)

for node in tree.breadth_first_iterator():
    print(node)
```

---

## Best Practices

### ✅ DO:
1. **Use generators** for simple iterations (more Pythonic)
2. **Raise StopIteration** when iterator is exhausted
3. **Create new iterators** from `__iter__()` (allow multiple iterations)
4. **Keep state in iterator** not in collection
5. **Use lazy evaluation** for large datasets

### ❌ DON'T:
1. **Don't modify collection** during iteration (unless iterator handles it)
2. **Don't reuse exhausted iterators** (create a new one)
3. **Don't put logic in `__iter__()`** (just return iterator)
4. **Don't load all data** in memory (use lazy evaluation)
5. **Don't create iterator class** when generator suffices

---

## Common Pitfalls

### Pitfall 1: Modifying During Iteration
```python
# ❌ BAD
for item in my_list:
    if condition(item):
        my_list.remove(item)  # Modifies list during iteration!

# ✅ GOOD
my_list = [item for item in my_list if not condition(item)]
```

### Pitfall 2: Exhausted Iterator
```python
# ❌ BAD
iterator = iter([1, 2, 3])
print(list(iterator))  # [1, 2, 3]
print(list(iterator))  # [] (exhausted!)

# ✅ GOOD
iterable = [1, 2, 3]
print(list(iterable))  # [1, 2, 3]
print(list(iterable))  # [1, 2, 3] (creates new iterator)
```

### Pitfall 3: Returning Collection from `__iter__()`
```python
# ❌ BAD
class MyCollection:
    def __iter__(self):
        return self._items  # Returns list, not iterator!

# ✅ GOOD
class MyCollection:
    def __iter__(self):
        return iter(self._items)  # Returns iterator
```

---

## Quick Reference

| Aspect | Iterator Pattern |
|--------|------------------|
| **Type** | Behavioral |
| **Intent** | Sequential access without exposing structure |
| **Key Methods** | `__iter__()`, `__next__()` |
| **Python Feature** | Built-in protocol, `for` loops |
| **Best Practice** | Use generators when possible |
| **Memory** | Lazy evaluation (efficient) |

---

## Summary

The Iterator Pattern is essential for:
- ✅ Traversing collections uniformly
- ✅ Hiding internal structure
- ✅ Supporting multiple iterations
- ✅ Memory-efficient processing
- ✅ Lazy evaluation

**Python Tip:** Use **generators** instead of iterator classes for cleaner, more Pythonic code!

Start with `iterator_01_basic.py` and work your way through the examples!
