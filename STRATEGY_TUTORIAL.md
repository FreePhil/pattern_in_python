# Strategy Pattern - Complete Tutorial

## Table of Contents
1. [Introduction](#introduction)
2. [What is the Strategy Pattern?](#what-is-the-strategy-pattern)
3. [When to Use Strategy Pattern](#when-to-use-strategy-pattern)
4. [Structure](#structure)
5. [Strategy vs State Pattern](#strategy-vs-state-pattern)
6. [Strategy vs If/Else Conditionals](#strategy-vs-ifelse-conditionals)
7. [Implementation Guide](#implementation-guide)
8. [Examples](#examples)
9. [Best Practices](#best-practices)
10. [Common Pitfalls](#common-pitfalls)
11. [Real-World Applications](#real-world-applications)

---

## Introduction

The Strategy pattern is a behavioral design pattern that enables selecting an algorithm at runtime. Instead of implementing a single algorithm directly, code receives runtime instructions on which algorithm to use from a family of algorithms.

**Key Benefits:**
- Eliminates complex conditional statements
- Promotes Open/Closed Principle
- Enables runtime algorithm selection
- Makes algorithms independently testable
- Improves code maintainability

---

## What is the Strategy Pattern?

### Definition

The Strategy pattern defines a family of algorithms, encapsulates each one, and makes them interchangeable. Strategy lets the algorithm vary independently from clients that use it.

### Components

1. **Strategy Interface**: Defines the common interface for all supported algorithms
2. **Concrete Strategies**: Implement different variations of the algorithm
3. **Context**: Maintains a reference to a Strategy object and delegates work to it
4. **Client**: Creates and configures the Context with a specific Strategy

### UML Diagram

```
┌─────────────────┐
│     Client      │
└────────┬────────┘
         │ creates
         ▼
┌─────────────────┐        ┌──────────────────┐
│     Context     │───────>│    <<interface>> │
│                 │        │     Strategy     │
│ - strategy      │        │                  │
│ + set_strategy()│        │ + algorithm()    │
│ + execute()     │        └────────┬─────────┘
└─────────────────┘                 │
                                    │ implements
                    ┌───────────────┼───────────────┐
                    │               │               │
            ┌───────▼───────┐ ┌─────▼─────┐ ┌─────▼─────┐
            │ConcreteStrategyA│ │ConcreteStrategyB│ │ConcreteStrategyC│
            │                │ │           │ │           │
            │+ algorithm()   │ │+ algorithm()│ │+ algorithm()│
            └────────────────┘ └───────────┘ └───────────┘
```

---

## When to Use Strategy Pattern

### Use Strategy Pattern When:

1. **Multiple Algorithm Variations**: You have multiple ways to perform the same operation
2. **Runtime Selection**: You need to select algorithms at runtime
3. **Avoiding Conditionals**: You want to eliminate complex if/else or switch statements
4. **Algorithm Encapsulation**: You want to isolate algorithm implementation details
5. **Independent Testing**: You need to test algorithms independently

### Example Scenarios:

- Different sorting algorithms (bubble, quick, merge)
- Payment processing methods (credit card, PayPal, crypto)
- Compression algorithms (zip, rar, 7z)
- Navigation routes (car, walk, bike, transit)
- Pricing strategies (regular, seasonal, promotional)
- Validation rules (different forms, different contexts)
- Export formats (PDF, Excel, CSV)

### Don't Use Strategy Pattern When:

- You only have one algorithm
- Algorithms never change
- The overhead of creating strategy classes outweighs benefits
- Simple if/else logic is sufficient and won't grow

---

## Structure

### Basic Implementation Pattern

```python
from abc import ABC, abstractmethod

# 1. Strategy Interface
class Strategy(ABC):
    @abstractmethod
    def execute(self, data):
        pass

# 2. Concrete Strategies
class ConcreteStrategyA(Strategy):
    def execute(self, data):
        # Algorithm A implementation
        return f"Strategy A: {data}"

class ConcreteStrategyB(Strategy):
    def execute(self, data):
        # Algorithm B implementation
        return f"Strategy B: {data}"

# 3. Context
class Context:
    def __init__(self, strategy: Strategy = None):
        self._strategy = strategy

    def set_strategy(self, strategy: Strategy):
        self._strategy = strategy

    def execute_strategy(self, data):
        return self._strategy.execute(data)

# 4. Client Usage
context = Context(ConcreteStrategyA())
result = context.execute_strategy("test")

# Change strategy at runtime
context.set_strategy(ConcreteStrategyB())
result = context.execute_strategy("test")
```

---

## Strategy vs State Pattern

Both patterns look similar structurally but serve different purposes:

### Strategy Pattern

**Purpose**: Select an algorithm from a family of algorithms

**Characteristics:**
- Client chooses and sets the strategy
- Strategies are typically independent
- Strategies don't know about each other
- Context doesn't change the strategy itself
- Focus: Different ways to do the same thing

**Example:**
```python
# Client selects compression algorithm
compressor = FileCompressor()
compressor.set_strategy(ZipStrategy())  # Client chooses
compressor.compress(file)

compressor.set_strategy(RarStrategy())  # Client changes
compressor.compress(file)
```

### State Pattern

**Purpose**: Change behavior when internal state changes

**Characteristics:**
- Object changes its own state
- States know about each other and can transition
- Context may change state automatically
- Object appears to change its class
- Focus: Different behaviors in different states

**Example:**
```python
# Document changes its own state
document = Document()
document.publish()  # Draft -> Moderation (automatic transition)
document.publish()  # Moderation -> Published (automatic transition)
```

### Key Differences Table

| Aspect | Strategy | State |
|--------|----------|-------|
| **Intent** | Algorithm selection | Behavior based on state |
| **Who changes** | Client changes strategy | Object changes its state |
| **Awareness** | Strategies are independent | States know transitions |
| **Focus** | How to do something | What to do based on state |
| **Example** | Payment methods | Order status flow |

---

## Strategy vs If/Else Conditionals

### The Problem with If/Else

```python
# BAD: Using conditionals
class PaymentProcessor:
    def process(self, amount, method, **credentials):
        if method == "credit_card":
            # Credit card logic here
            card = credentials['card_number']
            # ... 50 lines of code

        elif method == "paypal":
            # PayPal logic here
            email = credentials['email']
            # ... 50 lines of code

        elif method == "crypto":
            # Crypto logic here
            wallet = credentials['wallet']
            # ... 50 lines of code

        else:
            raise ValueError("Unknown method")
```

**Problems:**
1. **Violates Single Responsibility**: One class handles all payment types
2. **Violates Open/Closed Principle**: Must modify class to add new methods
3. **Hard to Test**: Can't test payment methods independently
4. **Code Duplication**: Similar validation logic repeated
5. **Long Methods**: Methods become hundreds of lines long
6. **Tight Coupling**: All payment logic coupled together
7. **Poor Maintainability**: Changes to one method risk breaking others

### The Solution: Strategy Pattern

```python
# GOOD: Using Strategy Pattern

# Each payment method is its own class
class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number, cvv, expiry):
        self.card_number = card_number
        self.cvv = cvv
        self.expiry = expiry

    def pay(self, amount):
        # Credit card logic here (50 lines in its own class)
        pass

class PayPalPayment(PaymentStrategy):
    def __init__(self, email, password):
        self.email = email
        self.password = password

    def pay(self, amount):
        # PayPal logic here (50 lines in its own class)
        pass

# Context is simple and clean
class PaymentProcessor:
    def __init__(self, strategy):
        self._strategy = strategy

    def process(self, amount):
        return self._strategy.pay(amount)

# Usage
processor = PaymentProcessor(CreditCardPayment("1234...", "123", "12/25"))
processor.process(100.00)
```

**Benefits:**
1. **Single Responsibility**: Each class has one purpose
2. **Open/Closed**: Add new payment methods without modifying existing code
3. **Testable**: Each payment method tested independently
4. **No Duplication**: Shared logic can be in base class
5. **Short Classes**: Each class is focused and manageable
6. **Loose Coupling**: Payment methods are independent
7. **Maintainable**: Changes are localized

### Comparison Table

| Aspect | If/Else Approach | Strategy Pattern |
|--------|------------------|------------------|
| **Adding new algorithm** | Modify existing code | Add new class |
| **Testing** | Test entire class | Test each strategy |
| **Code length** | One long class | Many small classes |
| **Maintainability** | Decreases with growth | Stays constant |
| **Coupling** | Tight | Loose |
| **SOLID principles** | Violates multiple | Follows all |

---

## Implementation Guide

### Step 1: Identify the Algorithm Family

Look for code with conditional logic choosing between algorithms:

```python
# This suggests a strategy pattern
if sort_type == "bubble":
    bubble_sort(data)
elif sort_type == "quick":
    quick_sort(data)
elif sort_type == "merge":
    merge_sort(data)
```

### Step 2: Define Strategy Interface

Create abstract base class with common method signature:

```python
from abc import ABC, abstractmethod

class SortStrategy(ABC):
    @abstractmethod
    def sort(self, data: List[int]) -> List[int]:
        """Sort the data using this algorithm."""
        pass

    @abstractmethod
    def get_name(self) -> str:
        """Return algorithm name."""
        pass
```

### Step 3: Implement Concrete Strategies

Create a class for each algorithm variant:

```python
class BubbleSortStrategy(SortStrategy):
    def sort(self, data: List[int]) -> List[int]:
        # Bubble sort implementation
        arr = data.copy()
        n = len(arr)
        for i in range(n):
            for j in range(0, n-i-1):
                if arr[j] > arr[j+1]:
                    arr[j], arr[j+1] = arr[j+1], arr[j]
        return arr

    def get_name(self) -> str:
        return "Bubble Sort"

class QuickSortStrategy(SortStrategy):
    def sort(self, data: List[int]) -> List[int]:
        # Quick sort implementation
        if len(data) <= 1:
            return data
        pivot = data[len(data) // 2]
        left = [x for x in data if x < pivot]
        middle = [x for x in data if x == pivot]
        right = [x for x in data if x > pivot]
        return self.sort(left) + middle + self.sort(right)

    def get_name(self) -> str:
        return "Quick Sort"
```

### Step 4: Create Context Class

Context maintains reference to strategy and delegates work:

```python
class Sorter:
    def __init__(self, strategy: SortStrategy = None):
        self._strategy = strategy or QuickSortStrategy()

    def set_strategy(self, strategy: SortStrategy):
        """Change strategy at runtime."""
        self._strategy = strategy

    def sort(self, data: List[int]) -> List[int]:
        """Sort using current strategy."""
        print(f"Sorting with {self._strategy.get_name()}")
        return self._strategy.sort(data)
```

### Step 5: Use the Pattern

```python
# Create context
sorter = Sorter()

# Use default strategy
data = [5, 2, 8, 1, 9]
result = sorter.sort(data)

# Change strategy at runtime
sorter.set_strategy(BubbleSortStrategy())
result = sorter.sort(data)

# One-liner with specific strategy
result = Sorter(QuickSortStrategy()).sort(data)
```

### Step 6: Add Strategy Selection Logic (Optional)

Create factory or selection logic:

```python
class StrategySelector:
    @staticmethod
    def select_sort_strategy(data_size: int) -> SortStrategy:
        """Select optimal strategy based on data size."""
        if data_size < 10:
            return BubbleSortStrategy()
        elif data_size < 1000:
            return QuickSortStrategy()
        else:
            return MergeSortStrategy()

# Use selector
data = [5, 2, 8, 1, 9]
strategy = StrategySelector.select_sort_strategy(len(data))
sorter = Sorter(strategy)
result = sorter.sort(data)
```

---

## Examples

### Example 1: Sorting Algorithms

See `strategy_01_basic.py` for complete implementation.

**Key Points:**
- Multiple sorting algorithms (bubble, quick, merge)
- Runtime selection based on data size
- Performance comparison between strategies
- Demonstrates elimination of if/else chains

### Example 2: Payment Processing

See `strategy_02_payment.py` for complete implementation.

**Key Points:**
- Different payment methods (credit card, PayPal, crypto)
- Each method has unique validation logic
- Type-safe credentials for each payment type
- Runtime method selection based on user choice

### Example 3: File Compression

See `strategy_03_compression.py` for complete implementation.

**Key Points:**
- Multiple compression algorithms (ZIP, RAR, 7-Zip)
- Strategy selection based on file type, size, speed requirements
- Different compression levels as strategy configuration
- Real-world optimization scenarios

### Example 4: Navigation System (Exercise)

See `strategy_05_exercise.py` for complete implementation.

**Key Points:**
- Different transportation modes (car, walk, bike, transit)
- Context-aware strategies (weather, time of day)
- Route comparison across strategies
- Complex real-world scenario

---

## Best Practices

### 1. Keep Strategies Stateless When Possible

```python
# GOOD: Stateless strategy (can be reused)
class QuickSortStrategy(SortStrategy):
    def sort(self, data):
        return self._quick_sort(data)

# ACCEPTABLE: Stateful strategy (configuration)
class CompressionStrategy:
    def __init__(self, level: int):
        self.level = level  # Configuration state is OK
```

### 2. Use Dependency Injection

```python
# GOOD: Strategy injected
class Processor:
    def __init__(self, strategy: Strategy):
        self._strategy = strategy

# AVOID: Creating strategy inside context
class Processor:
    def __init__(self):
        self._strategy = ConcreteStrategy()  # Too coupled
```

### 3. Provide Default Strategy

```python
# GOOD: Sensible default
class Navigator:
    def __init__(self, strategy: RouteStrategy = None):
        self._strategy = strategy or CarRouteStrategy()
```

### 4. Make Strategy Interface Focused

```python
# GOOD: Single responsibility
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> bool:
        pass

# AVOID: Kitchen sink interface
class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount): pass
    @abstractmethod
    def refund(self, amount): pass
    @abstractmethod
    def get_statement(self): pass
    @abstractmethod
    def update_card(self): pass  # Too many responsibilities
```

### 5. Use Type Hints

```python
# GOOD: Clear types
class Context:
    def __init__(self, strategy: Strategy):
        self._strategy: Strategy = strategy

    def set_strategy(self, strategy: Strategy) -> None:
        self._strategy = strategy
```

### 6. Consider Strategy Factory

```python
class StrategyFactory:
    _strategies = {
        'zip': ZipStrategy,
        'rar': RarStrategy,
        '7z': SevenZipStrategy,
    }

    @classmethod
    def create(cls, name: str) -> CompressionStrategy:
        strategy_class = cls._strategies.get(name.lower())
        if not strategy_class:
            raise ValueError(f"Unknown strategy: {name}")
        return strategy_class()
```

### 7. Document When to Use Each Strategy

```python
class SortStrategy(ABC):
    """
    Base class for sorting strategies.

    Available strategies:
    - BubbleSort: Best for small datasets (<10 elements)
    - QuickSort: Best for medium datasets (10-10000 elements)
    - MergeSort: Best for large datasets or when stability is needed
    """
```

### 8. Consider Strategy Combination

```python
# Multiple strategies can work together
class DataProcessor:
    def __init__(
        self,
        compression: CompressionStrategy,
        encryption: EncryptionStrategy
    ):
        self._compression = compression
        self._encryption = encryption

    def process(self, data):
        compressed = self._compression.compress(data)
        encrypted = self._encryption.encrypt(compressed)
        return encrypted
```

---

## Common Pitfalls

### 1. Over-Engineering Simple Cases

**Problem:**
```python
# Overkill for simple case
class AddStrategy(Strategy):
    def execute(self, a, b):
        return a + b

class SubtractStrategy(Strategy):
    def execute(self, a, b):
        return a - b

# Just use: result = a + b or a - b
```

**Solution:** Use strategy pattern only when you have actual complexity or expect growth.

### 2. Creating Too Many Strategies

**Problem:** Having 50 strategy classes that differ only slightly.

**Solution:** Use strategy configuration instead:

```python
# Better: Configure one strategy
class SortStrategy:
    def __init__(self, reverse=False, key=None):
        self.reverse = reverse
        self.key = key

# Instead of: AscendingSortStrategy, DescendingSortStrategy, etc.
```

### 3. Strategies That Are Too Similar

**Problem:** Duplicate code across strategies.

**Solution:** Use template method pattern or extract common logic to base class:

```python
class BaseCompressionStrategy(ABC):
    def compress(self, data):
        validated_data = self._validate(data)  # Common
        compressed = self._do_compress(validated_data)  # Varies
        return self._add_header(compressed)  # Common

    def _validate(self, data):
        # Common validation logic
        pass

    @abstractmethod
    def _do_compress(self, data):
        # Each strategy implements this
        pass
```

### 4. Context Knowing Too Much About Strategies

**Problem:**
```python
class Context:
    def execute(self, data):
        if isinstance(self._strategy, SlowStrategy):
            # Special handling - BAD!
            print("This might take a while...")
        return self._strategy.execute(data)
```

**Solution:** Keep context ignorant of specific strategies. Use strategy methods:

```python
class Strategy(ABC):
    @abstractmethod
    def get_estimated_time(self) -> str:
        pass

class Context:
    def execute(self, data):
        print(f"Estimated time: {self._strategy.get_estimated_time()}")
        return self._strategy.execute(data)
```

### 5. Not Considering Strategy Lifecycle

**Problem:** Creating new strategy instances repeatedly.

**Solution:** Reuse strategies when stateless:

```python
# Singleton or module-level instances
BUBBLE_SORT = BubbleSortStrategy()
QUICK_SORT = QuickSortStrategy()

sorter.set_strategy(QUICK_SORT)  # Reuse instance
```

### 6. Missing Validation in Context

**Problem:** No validation of strategy compatibility.

**Solution:** Add validation:

```python
class Navigator:
    def navigate(self, start, end):
        if not self._strategy.is_available(self._weather):
            raise ValueError(
                f"{self._strategy.get_name()} not available in {self._weather}"
            )
        return self._strategy.calculate_route(start, end)
```

---

## Real-World Applications

### 1. E-Commerce Platforms

**Use Case:** Pricing strategies

```python
class PricingStrategy(ABC):
    @abstractmethod
    def calculate_price(self, base_price, customer):
        pass

class RegularPricing(PricingStrategy):
    def calculate_price(self, base_price, customer):
        return base_price

class VIPPricing(PricingStrategy):
    def calculate_price(self, base_price, customer):
        return base_price * 0.9  # 10% discount

class SeasonalPricing(PricingStrategy):
    def calculate_price(self, base_price, customer):
        if self._is_holiday_season():
            return base_price * 1.2  # Price increase
        return base_price
```

**Companies:** Amazon, eBay, Shopify

### 2. Payment Processing

**Use Case:** Multiple payment gateways

```python
class PaymentGateway(ABC):
    @abstractmethod
    def process_payment(self, amount, currency):
        pass

class StripeGateway(PaymentGateway):
    # Stripe implementation
    pass

class PayPalGateway(PaymentGateway):
    # PayPal implementation
    pass

class SquareGateway(PaymentGateway):
    # Square implementation
    pass
```

**Companies:** Stripe, Square, Shopify

### 3. Navigation Applications

**Use Case:** Route calculation

```python
class RouteCalculator(ABC):
    @abstractmethod
    def calculate_route(self, start, end):
        pass

class FastestRouteCalculator(RouteCalculator):
    # Optimize for time
    pass

class ShortestRouteCalculator(RouteCalculator):
    # Optimize for distance
    pass

class ScenicRouteCalculator(RouteCalculator):
    # Optimize for views/POIs
    pass
```

**Companies:** Google Maps, Apple Maps, Waze

### 4. Data Processing

**Use Case:** Export formats

```python
class ExportStrategy(ABC):
    @abstractmethod
    def export(self, data):
        pass

class PDFExport(ExportStrategy):
    def export(self, data):
        # Generate PDF
        pass

class ExcelExport(ExportStrategy):
    def export(self, data):
        # Generate Excel
        pass

class CSVExport(ExportStrategy):
    def export(self, data):
        # Generate CSV
        pass
```

**Companies:** Tableau, Excel, Business Intelligence tools

### 5. Authentication Systems

**Use Case:** Authentication methods

```python
class AuthStrategy(ABC):
    @abstractmethod
    def authenticate(self, credentials):
        pass

class PasswordAuth(AuthStrategy):
    # Username/password
    pass

class OAuth2Auth(AuthStrategy):
    # OAuth2 flow
    pass

class BiometricAuth(AuthStrategy):
    # Fingerprint/Face ID
    pass

class TwoFactorAuth(AuthStrategy):
    # 2FA verification
    pass
```

**Companies:** Auth0, Okta, Firebase Auth

### 6. Logging Systems

**Use Case:** Log formatting and destinations

```python
class LogStrategy(ABC):
    @abstractmethod
    def log(self, message, level):
        pass

class FileLogStrategy(LogStrategy):
    # Log to file
    pass

class DatabaseLogStrategy(LogStrategy):
    # Log to database
    pass

class CloudLogStrategy(LogStrategy):
    # Log to cloud service (CloudWatch, etc.)
    pass
```

**Companies:** Splunk, Datadog, ELK Stack

### 7. Image Processing

**Use Case:** Filters and transformations

```python
class ImageFilterStrategy(ABC):
    @abstractmethod
    def apply(self, image):
        pass

class GrayscaleFilter(ImageFilterStrategy):
    pass

class SepiaFilter(ImageFilterStrategy):
    pass

class BlurFilter(ImageFilterStrategy):
    pass
```

**Companies:** Instagram, Photoshop, Canva

---

## Summary

### When to Use Strategy Pattern

**Use it when:**
- You have multiple algorithms for the same task
- You need to select algorithms at runtime
- You want to eliminate complex conditional logic
- You need independently testable algorithm variants

**Don't use it when:**
- You only have one algorithm
- Algorithms never change
- Simple if/else is sufficient

### Key Benefits

1. **Open/Closed Principle**: Add new strategies without modifying existing code
2. **Single Responsibility**: Each algorithm in its own class
3. **Runtime Flexibility**: Change algorithms dynamically
4. **Testability**: Test each algorithm independently
5. **Clean Code**: Eliminates complex conditionals

### Comparison with Alternatives

| Pattern | When to Use |
|---------|-------------|
| **Strategy** | Multiple algorithms, client chooses |
| **State** | Behavior changes with internal state |
| **Template Method** | Algorithm skeleton same, steps vary |
| **Command** | Encapsulate requests as objects |

---

## Additional Resources

### Files in This Tutorial

1. `strategy_01_basic.py` - Sorting algorithms implementation
2. `strategy_02_payment.py` - Payment processing example
3. `strategy_03_compression.py` - File compression strategies
4. `strategy_05_exercise.py` - Navigation system exercise

### Further Reading

- "Design Patterns: Elements of Reusable Object-Oriented Software" by Gang of Four
- "Head First Design Patterns" by Freeman & Freeman
- "Refactoring: Improving the Design of Existing Code" by Martin Fowler
- Python documentation on Abstract Base Classes (ABC module)

### Practice Exercises

1. Implement a text editor with different save strategies (local, cloud, git)
2. Create a game with different AI difficulty strategies
3. Build a notification system with different delivery strategies (email, SMS, push)
4. Design a caching system with different eviction strategies (LRU, LFU, FIFO)

---

## Conclusion

The Strategy pattern is a powerful tool for managing algorithm variations and eliminating complex conditional logic. By encapsulating each algorithm in its own class, you create maintainable, testable, and extensible code that follows SOLID principles.

Remember: The key to successful use of the Strategy pattern is recognizing when you have a family of interchangeable algorithms. When you find yourself writing complex if/else chains or switch statements to select between different behaviors, consider refactoring to the Strategy pattern.

Start with the examples provided, understand the core concepts, and practice applying the pattern to your own projects. With time, you'll develop an intuition for when and how to use this pattern effectively.

Happy coding!
