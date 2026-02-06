## Factory Method Pattern Tutorial

## What is the Factory Method Pattern?

The **Factory Method Pattern** defines an interface for creating objects, but lets subclasses decide which class to instantiate. Factory Method lets a class defer instantiation to subclasses.

### Real-World Analogy
Think of a logistics company that needs to deliver packages. The company has a planning department (creator) that decides what type of transport to use based on the destination. For nearby deliveries, they create trucks. For overseas, they create ships. For urgent, they create planes. The planning department doesn't care about the specific transport details—it just knows all transports can deliver.

---

## When to Use the Factory Method Pattern?

Use the Factory Method Pattern when:

1. ✅ You don't know exact types of objects ahead of time
2. ✅ You want to provide a library/framework with extension points
3. ✅ You want to delegate object creation to subclasses
4. ✅ You want to localize knowledge of which class to create
5. ✅ A class wants its subclasses to specify objects it creates
6. ✅ You need to decouple object creation from usage

---

## Tutorial Files (Run in Order)

### 1. `factory_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

Basic logistics transport example showing core concepts and comparison with if/elif.

```bash
python factory_01_basic.py
```

**What you'll learn:**
- Core factory method structure
- Product and Creator hierarchies
- Factory method vs if/elif comparison
- Template method pattern integration
- Polymorphism benefits

---

### 2. `factory_02_document.py`
**Difficulty:** ⭐⭐ Intermediate

Document creator system for PDF, Word, HTML, and Markdown formats.

```bash
python factory_02_document.py
```

**What you'll learn:**
- Multiple concrete products
- Template methods using factory method
- Real-world document export scenario
- Runtime format selection
- Extension without modification

---

### 3. `factory_03_ui.py`
**Difficulty:** ⭐⭐⭐ Advanced

Cross-platform UI component factory for Windows, Mac, and Linux.

```bash
python factory_03_ui.py
```

**What you'll learn:**
- Platform-specific implementations
- Auto-detection patterns
- Multiple factory methods (buttons, dialogs, menus)
- Abstract Factory relationship
- Cross-platform development patterns

---

### 4. `factory_05_exercise.py` - PRACTICE
**Difficulty:** ⭐⭐ Intermediate

Multi-channel notification system (Email, SMS, Push, Slack) with urgency levels.

```bash
python factory_05_exercise.py
```

**What you'll learn:**
- Complete factory implementation
- Multi-channel communication
- Urgency-based routing
- Bulk operations
- Solution included!

---

## Factory Method Pattern Structure

```
┌──────────────────┐
│     Creator      │ (Abstract)
├──────────────────┤
│ +factoryMethod() │ ← Factory Method (abstract)
│ +operation()     │ ← Template Method (uses factory method)
└────────┬─────────┘
         │
         │ creates
         ▼
    ┌─────────┐
    │ Product │ (Abstract)
    └─────────┘

         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌─────────┐ ┌─────────┐
│ConcreteA│ │ConcreteB│
└─────────┘ └─────────┘
    ▲         ▲
    │         │
    │ creates │ creates
    │         │
┌─────────┐ ┌─────────┐
│CreatorA │ │CreatorB │
└─────────┘ └─────────┘
```

---

## Key Components

### 1. **Product (Abstract)**
Defines the interface for objects the factory method creates.

```python
class Transport:
    def deliver(self, destination):
        raise NotImplementedError()
```

### 2. **Concrete Products**
Implement the Product interface.

```python
class Truck(Transport):
    def deliver(self, destination):
        return f"Delivering by truck to {destination}"

class Ship(Transport):
    def deliver(self, destination):
        return f"Delivering by ship to {destination}"
```

### 3. **Creator (Abstract)**
Declares the factory method that returns Product objects.

```python
class Logistics:
    def create_transport(self):
        """Factory method - subclasses override"""
        raise NotImplementedError()

    def plan_delivery(self, destination):
        """Template method - uses factory method"""
        transport = self.create_transport()
        return transport.deliver(destination)
```

### 4. **Concrete Creators**
Override factory method to return specific Product instances.

```python
class RoadLogistics(Logistics):
    def create_transport(self):
        return Truck()

class SeaLogistics(Logistics):
    def create_transport(self):
        return Ship()
```

### 5. **Client**
Works with Creator and Product through abstract interfaces.

```python
logistics = RoadLogistics()  # or SeaLogistics()
result = logistics.plan_delivery("New York")
```

---

## The Problem: Object Creation Without Factory Method

### ❌ Without Factory Method (if/elif approach)

```python
def deliver_package(transport_type, destination):
    if transport_type == "truck":
        return f"Delivering by truck to {destination}"
    elif transport_type == "ship":
        return f"Delivering by ship to {destination}"
    elif transport_type == "plane":
        return f"Delivering by plane to {destination}"
    else:
        return "Unknown transport type!"

# Usage
deliver_package("truck", "New York")
deliver_package("ship", "London")
```

**Problems:**
- ❌ Violates Open/Closed Principle (must modify function to add types)
- ❌ No polymorphism (just strings, not objects)
- ❌ Cannot reuse transport objects
- ❌ Hard to test individual transport types
- ❌ Cannot extend behavior
- ❌ Tight coupling between creation and usage

### ✅ With Factory Method

```python
class RoadLogistics(Logistics):
    def create_transport(self):
        return Truck()

# Usage
logistics = RoadLogistics()
result = logistics.plan_delivery("New York")
```

**Benefits:**
- ✅ Open/Closed Principle (add new types without modifying existing code)
- ✅ Polymorphism (objects with behavior)
- ✅ Reusable transport objects
- ✅ Easy to test (mock factory)
- ✅ Extensible (subclass creators)
- ✅ Loose coupling

---

## Factory Method vs Other Creational Patterns

### Factory Method vs Simple Factory (Static Factory)

| Aspect | Factory Method | Simple Factory |
|--------|----------------|----------------|
| **Type** | Design pattern (subclass-based) | Programming idiom |
| **Flexibility** | Very flexible (uses inheritance) | Less flexible (static method) |
| **Extension** | Override factory method | Modify static method |
| **Open/Closed** | Yes (add subclass) | No (modify method) |
| **Example** | `RoadLogistics.create_transport()` | `TransportFactory.create(type)` |

```python
# Simple Factory (NOT Factory Method Pattern)
class TransportFactory:
    @staticmethod
    def create(type):
        if type == "truck":
            return Truck()
        elif type == "ship":
            return Ship()
        # Must modify to add types ❌
```

### Factory Method vs Abstract Factory

| Aspect | Factory Method | Abstract Factory |
|--------|----------------|------------------|
| **Intent** | Create one product | Create families of related products |
| **Focus** | Single object creation | Multiple related objects |
| **Complexity** | Simpler | More complex |
| **Returns** | One product | Multiple products |
| **Example** | `create_transport()` | `create_button()`, `create_dialog()`, `create_menu()` |

```python
# Abstract Factory creates families of products
class UIFactory:
    def create_button(self): pass
    def create_dialog(self): pass
    def create_menu(self): pass

class WindowsFactory(UIFactory):
    def create_button(self): return WindowsButton()
    def create_dialog(self): return WindowsDialog()
    def create_menu(self): return WindowsMenu()
```

### Factory Method vs Builder

| Aspect | Factory Method | Builder |
|--------|----------------|---------|
| **Purpose** | Create object in single call | Construct object step-by-step |
| **Complexity** | Simple objects | Complex objects with many parts |
| **Steps** | One step | Multiple steps |
| **Focus** | Which type to create | How to build |
| **Example** | `create_transport()` → Truck | `builder.set_cpu().set_ram().build()` |

### Factory Method vs Prototype

| Aspect | Factory Method | Prototype |
|--------|----------------|-----------|
| **Creation** | Through subclasses | Through cloning |
| **Mechanism** | Inheritance | Delegation |
| **When** | Types known at design time | Types determined at runtime |
| **Example** | `RoadLogistics()` | `truck.clone()` |

---

## Template Method Pattern Integration

Factory Method often works with Template Method pattern:

```python
class Logistics:
    def create_transport(self):
        """Factory Method - subclasses override"""
        raise NotImplementedError()

    def plan_delivery(self, destination):
        """Template Method - defines algorithm skeleton"""
        # Step 1: Create transport (factory method)
        transport = self.create_transport()

        # Step 2: Prepare shipment
        print(f"Preparing shipment for {destination}")

        # Step 3: Deliver
        result = transport.deliver(destination)

        # Step 4: Confirm
        print("Delivery confirmed")

        return result
```

**Key Points:**
- Template method (`plan_delivery`) defines the algorithm
- Factory method (`create_transport`) is a step in the algorithm
- Subclasses customize by overriding factory method
- Template method stays the same

---

## Common Implementation Styles

### Style 1: Abstract Base Class

```python
from abc import ABC, abstractmethod

class Creator(ABC):
    @abstractmethod
    def factory_method(self):
        pass

    def operation(self):
        product = self.factory_method()
        return product.use()
```

### Style 2: Default Implementation

```python
class Creator:
    def factory_method(self):
        # Default product
        return DefaultProduct()

    def operation(self):
        product = self.factory_method()
        return product.use()

class CustomCreator(Creator):
    def factory_method(self):
        # Override for custom product
        return CustomProduct()
```

### Style 3: Parameterized Factory Method

```python
class Creator:
    def factory_method(self, type):
        if type == "A":
            return ProductA()
        elif type == "B":
            return ProductB()
        # Still violates Open/Closed
        # Better to use separate creators
```

---

## Real-World Examples

### 1. **Django Class-Based Views**
```python
class ListView(View):
    def get_queryset(self):
        """Factory method for queryset"""
        raise NotImplementedError()

class ArticleListView(ListView):
    def get_queryset(self):
        return Article.objects.all()
```

### 2. **Python Logging**
```python
class Logger:
    def get_handler(self):
        """Factory method"""
        raise NotImplementedError()

class FileLogger(Logger):
    def get_handler(self):
        return FileHandler('app.log')

class ConsoleLogger(Logger):
    def get_handler(self):
        return StreamHandler()
```

### 3. **Database Connectors**
```python
class DatabaseConnector:
    def create_connection(self):
        raise NotImplementedError()

class MySQLConnector(DatabaseConnector):
    def create_connection(self):
        return MySQLConnection(host, port)

class PostgreSQLConnector(DatabaseConnector):
    def create_connection(self):
        return PostgreSQLConnection(host, port)
```

### 4. **Document Parsers**
```python
class DocumentParser:
    def create_parser(self):
        raise NotImplementedError()

    def parse(self, file):
        parser = self.create_parser()
        return parser.parse(file)

class XMLParser(DocumentParser):
    def create_parser(self):
        return XMLParserImpl()

class JSONParser(DocumentParser):
    def create_parser(self):
        return JSONParserImpl()
```

### 5. **Game Character Spawners**
```python
class EnemySpawner:
    def create_enemy(self):
        raise NotImplementedError()

class ZombieSpawner(EnemySpawner):
    def create_enemy(self):
        return Zombie()

class DragonSpawner(EnemySpawner):
    def create_enemy(self):
        return Dragon()
```

---

## Best Practices

### ✅ DO:

1. **Use when you need flexibility in object creation**
   ```python
   # Good: Different creators for different contexts
   dev_logger = DevelopmentLoggerFactory()
   prod_logger = ProductionLoggerFactory()
   ```

2. **Keep factory method simple**
   ```python
   # Good: Just creates and returns
   def create_transport(self):
       return Truck()
   ```

3. **Use template methods to leverage factory methods**
   ```python
   # Good: Template method uses factory method
   def process(self):
       obj = self.create_object()
       return obj.process()
   ```

4. **Name factory methods clearly**
   ```python
   # Good names
   def create_transport(self): pass
   def make_notification(self): pass
   def build_connection(self): pass
   ```

5. **Return abstract types from factory method**
   ```python
   def create_transport(self) -> Transport:
       return Truck()  # Returns concrete, but type hint is abstract
   ```

### ❌ DON'T:

1. **Don't use if/elif in factory method**
   ```python
   # Bad: Defeats the purpose
   def create_transport(self, type):
       if type == "truck":
           return Truck()
       elif type == "ship":
           return Ship()
   # Use separate creators instead!
   ```

2. **Don't put business logic in factory method**
   ```python
   # Bad: Too much logic
   def create_transport(self):
       truck = Truck()
       truck.load_cargo()
       truck.check_fuel()
       truck.start_engine()
       return truck
   # Keep factory method simple!
   ```

3. **Don't use for simple object creation**
   ```python
   # Bad: Overkill
   class PointFactory:
       def create_point(self):
           return Point(0, 0)
   # Just use: point = Point(0, 0)
   ```

4. **Don't forget abstract base class**
   ```python
   # Bad: No common interface
   class TruckCreator:
       def create(self): return Truck()

   class ShipCreator:
       def create(self): return Ship()

   # Good: Common interface
   class Creator(ABC):
       @abstractmethod
       def create_transport(self): pass
   ```

---

## Advantages

✅ **Open/Closed Principle** - Open for extension, closed for modification
✅ **Single Responsibility Principle** - Separate creation from usage
✅ **Dependency Inversion Principle** - Depend on abstractions, not concretions
✅ **Loose Coupling** - Client doesn't know concrete classes
✅ **Testability** - Easy to mock factories
✅ **Flexibility** - Easy to introduce new product types
✅ **Code Reuse** - Template methods can be reused

---

## Disadvantages

❌ **Complexity** - Requires creating many subclasses
❌ **Indirection** - Extra layer between client and product
❌ **Overhead** - More classes to maintain
❌ **Learning Curve** - Not as intuitive as simple factory

**When NOT to use:**
- Simple object creation (just use constructor)
- Only one product type (no need for polymorphism)
- Product types never change (no need for flexibility)
- Small projects (overhead not worth it)

---

## Factory Method vs if/elif: Detailed Comparison

### Scenario: Adding a new transport type (Drone)

#### ❌ With if/elif:
```python
def deliver(transport_type, destination):
    if transport_type == "truck":
        return f"Truck delivering to {destination}"
    elif transport_type == "ship":
        return f"Ship delivering to {destination}"
    elif transport_type == "plane":
        return f"Plane delivering to {destination}"
    elif transport_type == "drone":  # MODIFY existing function
        return f"Drone delivering to {destination}"
```

**Problems:**
- Must modify existing function (violates Open/Closed)
- All transport logic in one place (violates Single Responsibility)
- Hard to test drone separately
- No behavior, just strings

#### ✅ With Factory Method:
```python
# Just add new classes (no modification!)
class Drone(Transport):
    def deliver(self, destination):
        return f"Drone delivering to {destination}"

class DroneLogistics(Logistics):
    def create_transport(self):
        return Drone()

# Existing code unchanged!
```

**Benefits:**
- No modification of existing code (Open/Closed ✓)
- Each transport is isolated (Single Responsibility ✓)
- Easy to test drone separately
- Full object with behavior

---

## Common Use Cases

### 1. **Plugin Systems**
```python
class PluginLoader:
    def load_plugin(self, name):
        raise NotImplementedError()

class JSONPluginLoader(PluginLoader):
    def load_plugin(self, name):
        return JSONPlugin(name)
```

### 2. **ORM Query Builders**
```python
class QueryBuilder:
    def create_query(self):
        raise NotImplementedError()

class MySQLQueryBuilder(QueryBuilder):
    def create_query(self):
        return MySQLQuery()
```

### 3. **File Format Exporters**
```python
class Exporter:
    def create_writer(self):
        raise NotImplementedError()

class PDFExporter(Exporter):
    def create_writer(self):
        return PDFWriter()
```

### 4. **Authentication Providers**
```python
class AuthProvider:
    def create_authenticator(self):
        raise NotImplementedError()

class OAuth2Provider(AuthProvider):
    def create_authenticator(self):
        return OAuth2Authenticator()
```

### 5. **Message Queue Handlers**
```python
class MessageHandler:
    def create_queue(self):
        raise NotImplementedError()

class RabbitMQHandler(MessageHandler):
    def create_queue(self):
        return RabbitMQQueue()
```

---

## Testing with Factory Method

### Easy to Mock

```python
class MockTransport(Transport):
    def deliver(self, destination):
        return f"Mock delivery to {destination}"

class MockLogistics(Logistics):
    def create_transport(self):
        return MockTransport()

# Test
def test_delivery():
    logistics = MockLogistics()
    result = logistics.plan_delivery("Test City")
    assert "Mock delivery" in result
```

### Easy to Test Individual Products

```python
def test_truck():
    truck = Truck()
    assert "truck" in truck.deliver("NYC").lower()

def test_ship():
    ship = Ship()
    assert "ship" in ship.deliver("London").lower()
```

---

## Quick Reference

| Aspect | Factory Method Pattern |
|--------|------------------------|
| **Type** | Creational |
| **Intent** | Define interface for creating objects, let subclasses decide |
| **Use when** | Need flexibility in object creation |
| **Key feature** | Factory method in base class, overridden in subclasses |
| **Benefits** | Loose coupling, extensibility, testability |
| **Drawbacks** | More classes, complexity |

---

## Summary

The Factory Method Pattern is essential for:
- ✅ Creating objects without specifying exact classes
- ✅ Deferring instantiation to subclasses
- ✅ Building extensible frameworks
- ✅ Maintaining loose coupling
- ✅ Following SOLID principles

**Remember:** Use Factory Method when you need flexibility in object creation and expect to add new types. For simple creation, just use constructors!

**Key Insight:** Factory Method is about **delegation** - the creator delegates object creation to subclasses. This makes your code open for extension but closed for modification.

Start with `factory_01_basic.py` and work your way through the examples!
