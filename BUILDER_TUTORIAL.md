## Builder Pattern Tutorial

## What is the Builder Pattern?

The **Builder Pattern** separates the construction of a complex object from its representation, allowing the same construction process to create different representations. It's used to construct complex objects step by step.

### Real-World Analogy
Think of building a custom burger at a restaurant. You start with a bun, then add ingredients step by step: patty, cheese, lettuce, tomato, pickles, sauce. The same process can create different burgers (veggie burger, double cheeseburger, etc.).

---

## When to Use the Builder Pattern?

Use the Builder Pattern when:

1. ✅ Object has many parameters (especially optional ones)
2. ✅ You want to avoid "telescoping constructors" (multiple constructor overloads)
3. ✅ Construction process must allow different representations
4. ✅ Object construction is complex with multiple steps
5. ✅ You want to create immutable objects
6. ✅ You need to validate object before creation

---

## Tutorial Files (Run in Order)

### 1. `builder_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

Computer builder showing core concepts and comparison with constructors.

```bash
python builder_01_basic.py
```

**What you'll learn:**
- Basic builder structure
- Fluent interface (method chaining)
- Director pattern
- Builder vs constructor comparison

---

### 2. `builder_02_house.py`
**Difficulty:** ⭐⭐ Intermediate

Classic house building example with different builders (Wooden, Brick, Modern).

```bash
python builder_02_house.py
```

**What you'll learn:**
- Multiple builder implementations
- Same process, different products
- Builder interface
- Director for preset configurations

---

### 3. `builder_03_query.py`
**Difficulty:** ⭐⭐ Intermediate

SQL query builder demonstrating practical real-world use.

```bash
python builder_03_query.py
```

**What you'll learn:**
- Practical query building
- Fluent API design
- Type safety benefits
- How ORMs work internally

---

### 4. `builder_04_fluent.py`
**Difficulty:** ⭐⭐⭐ Advanced

Multiple fluent builder examples (HTTP, Email, Config).

```bash
python builder_04_fluent.py
```

**What you'll learn:**
- Fluent interface patterns
- Convenience methods
- Method aliases
- Real-world API design

---

### 5. `builder_05_exercise.py` - PRACTICE
**Difficulty:** ⭐⭐ Intermediate

Build an RPG character creation system with validation.

```bash
python builder_05_exercise.py
```

**What you'll learn:**
- Complete builder implementation
- Validation techniques
- Preset vs custom builds
- Solution included!

---

## Builder Pattern Structure

```
┌─────────┐
│Director │ (optional)
└────┬────┘
     │ uses
     ▼
┌─────────┐     builds    ┌─────────┐
│Builder  │─────────────>│ Product │
└─────────┘              └─────────┘
│ step1() │
│ step2() │
│ build() │
└─────────┘

Client can use:
- Builder directly (custom)
- Director (presets)
```

---

## Key Components

### 1. **Product**
The complex object being built.

```python
class Computer:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.storage = None
        self.gpu = None
```

### 2. **Builder**
Provides interface for building parts.

```python
class ComputerBuilder:
    def __init__(self):
        self.computer = Computer()

    def set_cpu(self, cpu):
        self.computer.cpu = cpu
        return self  # For chaining

    def set_ram(self, ram):
        self.computer.ram = ram
        return self

    def build(self):
        return self.computer
```

### 3. **Director** (Optional)
Knows how to build specific configurations.

```python
class ComputerDirector:
    def __init__(self, builder):
        self.builder = builder

    def build_gaming_pc(self):
        return (self.builder
                .set_cpu("i9")
                .set_ram("32GB")
                .set_gpu("RTX 4090")
                .build())
```

### 4. **Client**
Uses builder or director to create objects.

```python
# Using director
director = ComputerDirector(ComputerBuilder())
gaming_pc = director.build_gaming_pc()

# Using builder directly
custom_pc = (ComputerBuilder()
             .set_cpu("Ryzen 9")
             .set_ram("64GB")
             .build())
```

---

## Telescoping Constructor Problem

### ❌ Without Builder (Telescoping Constructor Hell)

```python
class Computer:
    def __init__(self, cpu, ram, storage,
                 gpu=None, os=None, monitor=None,
                 keyboard=None, mouse=None):
        # Too many parameters!
        # Hard to remember order
        # Lots of None values

# Usage is confusing
pc = Computer("i7", "16GB", "512GB", None, "Windows", None, None, None)
# What do all those Nones mean?
```

**Problems:**
- ❌ Too many parameters (hard to remember order)
- ❌ Optional parameters need None or defaults
- ❌ Not clear what each parameter is
- ❌ Can't add new parameters without breaking existing code
- ❌ No validation

### ✅ With Builder

```python
pc = (ComputerBuilder()
      .set_cpu("i7")
      .set_ram("16GB")
      .set_storage("512GB")
      .set_os("Windows")
      .build())
# Clear, readable, flexible!
```

**Benefits:**
- ✅ Clear what each parameter is
- ✅ Optional parameters just not called
- ✅ Can add new methods without breaking code
- ✅ Validation in `build()`
- ✅ Immutable object (if desired)

---

## Fluent Interface (Method Chaining)

**Key:** Return `self` from each method.

```python
class Builder:
    def method1(self, value):
        self.object.property1 = value
        return self  # Returns builder for chaining

    def method2(self, value):
        self.object.property2 = value
        return self

# Usage
obj = (Builder()
       .method1("value1")
       .method2("value2")
       .build())
```

**Benefits:**
- Reads like natural language
- IDE autocomplete helps
- Clear construction flow
- Concise, expressive code

---

## Builder vs Other Patterns

### Builder vs Factory

| Aspect | Builder | Factory |
|--------|---------|---------|
| **Purpose** | Construct complex object step-by-step | Create object in one call |
| **Complexity** | Multiple steps | Single step |
| **Focus** | How to build | What to build |
| **Configuration** | Many options | Limited options |
| **Example** | Computer with 10+ options | Create logger (File/Console) |

### Builder vs Abstract Factory

| Aspect | Builder | Abstract Factory |
|--------|---------|------------------|
| **Intent** | Build one complex object | Create families of objects |
| **Process** | Step-by-step | All at once |
| **Result** | Single product | Multiple related products |
| **Example** | Build a house | Create UI components (Button, Input, Dialog) |

---

## Implementation Styles

### Style 1: Separate Builder and Product

```python
class Product:
    pass

class Builder:
    def __init__(self):
        self.product = Product()

    def build(self):
        return self.product
```

**Pros:** Clear separation
**Cons:** Product is mutable

### Style 2: Immutable Product

```python
class Product:
    def __init__(self, cpu, ram, storage):
        self._cpu = cpu  # Private, immutable
        self._ram = ram
        self._storage = storage

class Builder:
    def build(self):
        return Product(self.cpu, self.ram, self.storage)
```

**Pros:** Product is immutable
**Cons:** Constructor still has parameters

### Style 3: Inner Builder (Java-style)

```python
class Product:
    class Builder:
        def __init__(self):
            self._cpu = None

        def cpu(self, cpu):
            self._cpu = cpu
            return self

        def build(self):
            return Product(self._cpu, ...)

    def __init__(self, cpu, ram):
        self.cpu = cpu
        self.ram = ram

# Usage
product = Product.Builder().cpu("i7").build()
```

**Pros:** Builder is part of Product
**Cons:** More complex structure

---

## Common Use Cases

### 1. **Configuration Objects**
```python
config = (ConfigBuilder()
          .database("localhost", 5432)
          .cache("redis", ttl=3600)
          .logging("DEBUG")
          .build())
```

### 2. **HTTP Requests**
```python
request = (RequestBuilder()
           .get("https://api.example.com")
           .header("Authorization", "Bearer token")
           .timeout(30)
           .build())
```

### 3. **SQL Queries**
```python
query = (QueryBuilder()
         .select("name", "email")
         .from_table("users")
         .where("active = true")
         .build())
```

### 4. **Document Generation**
```python
pdf = (PDFBuilder()
       .add_title("Report")
       .add_paragraph("Introduction...")
       .add_image("chart.png")
       .build())
```

### 5. **Game Characters**
```python
character = (CharacterBuilder()
             .name("Hero")
             .class_type("Warrior")
             .strength(18)
             .equip("Sword")
             .build())
```

### 6. **Test Data**
```python
user = (UserBuilder()
        .with_name("John")
        .with_email("john@test.com")
        .with_role("admin")
        .build())
```

---

## Best Practices

### ✅ DO:

1. **Return `self` for chaining**
   ```python
   def set_value(self, value):
       self.object.value = value
       return self  # Enable chaining
   ```

2. **Provide convenience methods**
   ```python
   def high_priority(self):
       return self.priority("high")
   ```

3. **Validate in `build()`**
   ```python
   def build(self):
       if not self.object.required_field:
           raise ValueError("Missing required field")
       return self.object
   ```

4. **Use meaningful names**
   ```python
   # Good
   .set_cpu("i9")
   # Bad
   .cpu("i9")  # Is it setting or getting?
   ```

5. **Provide default values**
   ```python
   def __init__(self):
       self.computer = Computer()
       self.computer.os = "Windows 11"  # Sensible default
   ```

### ❌ DON'T:

1. **Don't use for simple objects**
   ```python
   # Overkill for simple object
   Point(x=10, y=20)  # Just use constructor
   ```

2. **Don't make everything chainable**
   ```python
   # build() shouldn't return self
   def build(self):
       return self.object  # Return product, not self
   ```

3. **Don't skip validation**
   ```python
   # Always validate before returning
   def build(self):
       # Missing validation!
       return self.object
   ```

4. **Don't mutate after build**
   ```python
   # Bad: Product is mutable
   computer = builder.build()
   computer.cpu = "different cpu"  # Breaks immutability
   ```

---

## Builder Pattern in Python

### Using `@property` for Validation

```python
class ComputerBuilder:
    @property
    def computer(self):
        if not self._cpu:
            raise ValueError("CPU required")
        return self._computer
```

### Using Keyword Arguments

```python
class Builder:
    def __init__(self, **kwargs):
        self.object = Product()
        for key, value in kwargs.items():
            setattr(self.object, key, value)
```

### Using Dataclasses (Python 3.7+)

```python
from dataclasses import dataclass

@dataclass(frozen=True)  # Immutable
class Product:
    cpu: str
    ram: str

class Builder:
    def build(self):
        return Product(cpu=self.cpu, ram=self.ram)
```

---

## Real-World Examples

### Python Libraries

**SQLAlchemy** (Query Builder)
```python
query = (session.query(User)
         .filter(User.age > 18)
         .order_by(User.name)
         .limit(10))
```

**Requests-Toolbelt** (HTTP Builder)
```python
request = (RequestBuilder()
           .get(url)
           .headers(headers)
           .timeout(30)
           .build())
```

**PyTest** (Test Fixtures)
```python
@pytest.fixture
def user_builder():
    return UserBuilder()
```

### Other Languages

**Java - StringBuilder**
```java
String result = new StringBuilder()
    .append("Hello")
    .append(" ")
    .append("World")
    .toString();
```

**C# - Fluent Assertions**
```csharp
result.Should()
    .BeOfType<int>()
    .And
    .BeGreaterThan(0);
```

---

## Advantages

✅ **Readability** - Clear, self-documenting code
✅ **Flexibility** - Easy to add/remove optional parameters
✅ **Immutability** - Can create immutable objects
✅ **Validation** - Validate before construction
✅ **Reusability** - Director reuses building logic
✅ **Testability** - Easy to create test objects
✅ **Extensibility** - Add new builders without changing code

---

## Disadvantages

❌ **Verbosity** - More code than simple constructor
❌ **Complexity** - Overkill for simple objects
❌ **Memory** - Extra builder object created
❌ **Learning Curve** - More complex than factory

**When NOT to use:**
- Simple objects with 2-3 parameters
- No optional parameters
- No validation needed
- Object rarely created

---

## Quick Reference

| Aspect | Builder Pattern |
|--------|-----------------|
| **Type** | Creational |
| **Intent** | Construct complex objects step-by-step |
| **Use when** | Many parameters, complex construction |
| **Key feature** | Fluent interface (method chaining) |
| **Benefits** | Readable, flexible, immutable |
| **Drawbacks** | Verbose, complex for simple objects |

---

## Summary

The Builder Pattern is essential for:
- ✅ Constructing complex objects with many parameters
- ✅ Avoiding telescoping constructors
- ✅ Creating immutable objects
- ✅ Validating objects before creation
- ✅ Providing readable, maintainable code

**Remember:** Use builders for complex objects, simple constructors for simple objects!

Start with `builder_01_basic.py` and work your way through the examples!
