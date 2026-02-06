# Decorator Pattern Tutorial

## What is the Decorator Pattern?

The **Decorator Pattern** allows you to add new functionality to an object dynamically without altering its structure. It provides a flexible alternative to subclassing for extending functionality.

### Real-World Analogy
Think of decorating a Christmas tree. The tree is the base object, and you add decorations (lights, ornaments, tinsel) one by one. Each decoration wraps the tree and adds new features without changing the tree itself.

---

## When to Use the Decorator Pattern?

Use the Decorator Pattern when:

1. ✅ You want to add responsibilities to individual objects dynamically
2. ✅ You want to add features without modifying existing code (Open/Closed Principle)
3. ✅ Extension by subclassing is impractical (leads to class explosion)
4. ✅ You need to add/remove features at runtime
5. ✅ You want to combine features in different ways
6. ✅ You have multiple optional features that can be combined

---

## Tutorial Files (Run in Order)

### 1. `decorator_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

Coffee shop example with add-ons (milk, sugar, whipped cream).

```bash
python decorator_01_basic.py
```

**What you'll learn:**
- Basic decorator structure
- How decorators wrap objects
- Stacking multiple decorators
- The wrapping mechanism

---

### 2. `decorator_02_notifications.py`
**Difficulty:** ⭐⭐ Intermediate

Real-world notification system with logging, encryption, timestamps, etc.

```bash
python decorator_02_notifications.py
```

**What you'll learn:**
- Practical use case with multiple decorators
- How decorators add cross-cutting concerns
- Runtime feature addition
- Combining decorators for complex behavior

---

### 3. `decorator_03_text.py`
**Difficulty:** ⭐⭐ Intermediate

Text formatting with bold, italic, uppercase, colors, etc.

```bash
python decorator_03_text.py
```

**What you'll learn:**
- Composable decorators
- Building complex formatting from simple pieces
- Different types of decorators (HTML, Markdown, ANSI)

---

### 4. `decorator_04_streams.py`
**Difficulty:** ⭐⭐⭐ Advanced

I/O streams with buffering, compression, encryption (like Python's file I/O).

```bash
python decorator_04_streams.py
```

**What you'll learn:**
- Real-world Python example (gzip, codecs, io modules)
- How Python uses decorator pattern internally
- Complex decorator stacking

---

### 5. `decorator_05_exercise.py` - PRACTICE
**Difficulty:** ⭐⭐ Intermediate

Build a pizza ordering system with toppings.

```bash
python decorator_05_exercise.py
```

**What you'll learn:**
- Hands-on implementation
- Solution included with explanations
- Avoiding class explosion

---

## Decorator Pattern Structure

```
        ┌──────────────┐
        │  Component   │
        │  (interface) │
        └──────▲───────┘
               │
         ┌─────┴──────┐
         │            │
┌────────┴─────┐  ┌───┴──────────┐
│   Concrete   │  │  Decorator   │◆───┐
│  Component   │  │   (base)     │    │ wraps
└──────────────┘  └───▲──────────┘    │
                      │                │
              ┌───────┴────────┐       │
              │                │       │
        ┌─────┴──────┐  ┌──────┴─────┐│
        │ Concrete   │  │ Concrete   ││
        │ Decorator  │  │ Decorator  ││
        │     A      │  │     B      ││
        └────────────┘  └────────────┘│
              │                        │
              └────────────────────────┘
```

**Key:** Decorator IS-A Component AND HAS-A Component

---

## Key Components

### 1. **Component Interface**
Defines the interface for objects that can be decorated.

```python
class Coffee:
    def cost(self):
        pass

    def description(self):
        pass
```

### 2. **Concrete Component**
The base object that can be decorated.

```python
class SimpleCoffee(Coffee):
    def cost(self):
        return 2.0

    def description(self):
        return "Simple Coffee"
```

### 3. **Decorator Base Class**
Wraps a component and maintains the same interface.

```python
class CoffeeDecorator(Coffee):
    def __init__(self, coffee):
        self._coffee = coffee  # Wraps component

    def cost(self):
        return self._coffee.cost()

    def description(self):
        return self._coffee.description()
```

### 4. **Concrete Decorators**
Add specific functionality.

```python
class MilkDecorator(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 0.5  # Add milk cost

    def description(self):
        return self._coffee.description() + ", Milk"
```

---

## Class Explosion Problem

### Without Decorator Pattern

For a coffee shop with:
- 3 base coffees (Espresso, Latte, Cappuccino)
- 4 add-ons (Milk, Sugar, Whip, Vanilla)

You'd need classes for every combination:
```
EspressoWithMilk
EspressoWithSugar
EspressoWithMilkAndSugar
EspressoWithMilkAndSugarAndWhip
LatteWithMilk
LatteWithSugar
... and so on

Total: 3 × 2^4 = 48 classes! 💥
```

### With Decorator Pattern

```
Base coffees:    3 classes (Espresso, Latte, Cappuccino)
Decorators:      4 classes (Milk, Sugar, Whip, Vanilla)
Total:           7 classes ✅

Can still create: 3 × 2^4 = 48 combinations!
```

---

## Usage Examples

### Basic Wrapping

```python
# Start with base
coffee = SimpleCoffee()

# Add milk
coffee = MilkDecorator(coffee)

# Add sugar
coffee = SugarDecorator(coffee)

# Add whip
coffee = WhipDecorator(coffee)

print(coffee.description())  # "Simple Coffee, Milk, Sugar, Whipped Cream"
print(coffee.cost())         # 2.0 + 0.5 + 0.2 + 0.7 = 3.4
```

### Nested Wrapping (Alternative Syntax)

```python
coffee = WhipDecorator(
           SugarDecorator(
             MilkDecorator(
               SimpleCoffee()
             )
           )
         )
```

### Runtime Flexibility

```python
# Start simple
notification = BasicNotifier()

# User wants logging? Add it!
if user_wants_logging:
    notification = LoggingDecorator(notification)

# User wants encryption? Add it!
if user_wants_encryption:
    notification = EncryptionDecorator(notification)

# Same interface, different behavior!
notification.send("Hello!")
```

---

## Decorator vs Other Patterns

### Decorator vs Adapter

| Aspect | Decorator | Adapter |
|--------|-----------|---------|
| **Intent** | Add functionality | Make interfaces compatible |
| **Interface** | Same interface | Different interface |
| **When** | Enhance objects | Fix incompatibility |
| **Wrapping** | Multiple layers | Single layer |

### Decorator vs Inheritance

| Aspect | Decorator | Inheritance |
|--------|-----------|-------------|
| **Binding** | Runtime | Compile-time |
| **Flexibility** | High (mix & match) | Low (fixed hierarchy) |
| **Classes** | Fewer classes | More classes |
| **Combination** | Easy | Hard (class explosion) |

### Decorator vs Proxy

| Aspect | Decorator | Proxy |
|--------|-----------|-------|
| **Purpose** | Add functionality | Control access |
| **Layers** | Multiple decorators | Usually single proxy |
| **Focus** | Enhancement | Access control, lazy loading |

---

## Common Use Cases

### 1. **I/O Streams**
```python
# Python's file I/O uses decorator pattern
f = open('file.txt')                    # Base
f = io.BufferedReader(f)                # Buffering decorator
f = gzip.GzipFile(fileobj=f)            # Compression decorator
```

### 2. **GUI Components**
```python
window = Window()
window = ScrollBarDecorator(window)
window = BorderDecorator(window)
```

### 3. **Logging/Monitoring**
```python
service = PaymentService()
service = LoggingDecorator(service)
service = MetricsDecorator(service)
service = CachingDecorator(service)
```

### 4. **Authentication/Authorization**
```python
endpoint = APIEndpoint()
endpoint = AuthenticationDecorator(endpoint)
endpoint = RateLimitDecorator(endpoint)
endpoint = ValidationDecorator(endpoint)
```

### 5. **Text Processing**
```python
text = PlainText("Hello")
text = BoldDecorator(text)
text = ItalicDecorator(text)
text = UppercaseDecorator(text)
```

---

## Python's Built-in Decorators

Python has syntactic sugar for decorators using `@`:

```python
@login_required
@cache_result
@log_execution_time
def my_function():
    pass

# Equivalent to:
my_function = login_required(cache_result(log_execution_time(my_function)))
```

**Note:** Python's `@decorator` syntax is related but not identical to the Decorator Pattern. It's a language feature that can implement the pattern.

---

## Best Practices

### ✅ DO:
1. **Keep decorators focused** - One responsibility per decorator
2. **Use consistent interfaces** - Decorator and component should match
3. **Make decorators transparent** - Client shouldn't know they're decorators
4. **Support stacking** - Decorators should work when layered
5. **Order matters** - Document if decorator order is important

### ❌ DON'T:
1. **Don't modify wrapped object** - Decorators should add, not change
2. **Don't create dependencies** - Decorators should be independent
3. **Don't use for static features** - Use inheritance instead
4. **Don't overuse** - Too many layers = complexity
5. **Don't break interface** - Maintain the same contract

---

## Advantages

✅ **Open/Closed Principle** - Open for extension, closed for modification
✅ **Single Responsibility** - Each decorator has one job
✅ **Flexible** - Add/remove features at runtime
✅ **Composable** - Mix and match decorators
✅ **No class explosion** - Fewer classes needed
✅ **Reusable** - Decorators work with any component

---

## Disadvantages

❌ **Complexity** - Many small objects can be hard to debug
❌ **Order matters** - Decorator order can affect behavior
❌ **Identity issues** - Wrapped object != original object
❌ **Overuse** - Too many decorators = maintenance burden
❌ **Type checking** - Can confuse type systems

---

## Real-World Examples in Python

### Example 1: File I/O
```python
import gzip
import io

# Base file stream
f = open('data.txt', 'rb')

# Add buffering
f = io.BufferedReader(f)

# Add compression
f = gzip.GzipFile(fileobj=f)

# All use the same interface: read(), write(), close()
```

### Example 2: Django Middleware
```python
# Each middleware decorates the request/response
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',     # Decorator 1
    'django.middleware.common.CommonMiddleware',         # Decorator 2
    'django.middleware.csrf.CsrfViewMiddleware',        # Decorator 3
    'django.middleware.auth.AuthenticationMiddleware',   # Decorator 4
]
```

### Example 3: Flask Routes
```python
from flask import Flask

@app.route('/admin')           # Decorator 3
@login_required                # Decorator 2
@admin_required                # Decorator 1
def admin_panel():
    return "Admin Panel"
```

---

## Quick Reference

| Aspect | Decorator Pattern |
|--------|-------------------|
| **Type** | Structural |
| **Intent** | Add functionality dynamically |
| **Structure** | IS-A + HAS-A (wrapper) |
| **Benefits** | Flexibility, composition |
| **Drawbacks** | Complexity, order matters |
| **Use when** | Runtime feature addition needed |

---

## Summary

The Decorator Pattern is essential for:
- ✅ Adding features without inheritance
- ✅ Avoiding class explosion
- ✅ Runtime flexibility
- ✅ Following Open/Closed Principle
- ✅ Creating composable systems

**Remember:** Decorator WRAPS objects to ADD behavior, not REPLACE it!

Start with `decorator_01_basic.py` and work your way through the examples!
