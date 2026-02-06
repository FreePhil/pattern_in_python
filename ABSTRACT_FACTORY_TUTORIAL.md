## Abstract Factory Pattern Tutorial

## What is the Abstract Factory Pattern?

The **Abstract Factory Pattern** provides an interface for creating families of related or dependent objects without specifying their concrete classes. It's a factory of factories that creates objects that are designed to work together.

### Real-World Analogy
Think of a furniture store with different style collections (Modern, Victorian, Art Deco). Each collection is a complete family with matching chair, sofa, and coffee table. You don't mix Victorian chairs with Modern sofas - you get a complete matching set. The store catalog (Abstract Factory) lets you choose a style, and guarantees all pieces match.

---

## When to Use the Abstract Factory Pattern?

Use the Abstract Factory Pattern when:

1. ✅ System needs multiple families of related products
2. ✅ Products in a family must be used together
3. ✅ You want to enforce constraints (no mixing families)
4. ✅ Product families need to be swappable
5. ✅ You want to hide concrete implementations from clients
6. ✅ System configured with one of multiple product families

---

## Tutorial Files (Run in Order)

### 1. `abstract_factory_01_basic.py` - START HERE
**Difficulty:** ⭐ Beginner

GUI toolkit example showing Windows/Mac/Linux UI families (Button + Checkbox).

```bash
python abstract_factory_01_basic.py
```

**What you'll learn:**
- Basic Abstract Factory structure
- Product families concept
- Factory vs Abstract Factory difference
- Consistency guarantees

---

### 2. `abstract_factory_02_furniture.py`
**Difficulty:** ⭐⭐ Intermediate

Furniture shop with Modern/Victorian/Art Deco families (Chair, Sofa, Table).

```bash
python abstract_factory_02_furniture.py
```

**What you'll learn:**
- Multiple product families
- Style consistency
- Why families matter
- Real-world furniture example

---

### 3. `abstract_factory_03_database.py`
**Difficulty:** ⭐⭐⭐ Advanced

Database connectors for MySQL/PostgreSQL/MongoDB families.

```bash
python abstract_factory_03_database.py
```

**What you'll learn:**
- Database abstraction
- Runtime factory selection
- Configuration-based factories
- Real-world database portability

---

### 5. `abstract_factory_05_exercise.py` - PRACTICE
**Difficulty:** ⭐⭐ Intermediate

Build a restaurant menu system with Italian/Japanese/Mexican cuisines.

```bash
python abstract_factory_05_exercise.py
```

**What you'll learn:**
- Complete Abstract Factory implementation
- Menu families (appetizer, main, dessert, beverage)
- Price calculation
- Solution included!

---

## Abstract Factory Pattern Structure

```
┌──────────────────┐
│ AbstractFactory  │
├──────────────────┤
│ createProductA() │
│ createProductB() │
└────────▲─────────┘
         │ implements
         │
    ┌────┴────┐
    │         │
┌───┴────┐ ┌─┴──────┐
│Factory1│ │Factory2│
└────┬───┘ └───┬────┘
     │         │
     │creates  │creates
     ▼         ▼
ProductA1  ProductA2
ProductB1  ProductB2

All products from Factory1 work together.
All products from Factory2 work together.
```

---

## Key Components

### 1. **Abstract Products**
Interfaces for each product type in the family.

```python
class Button:
    def paint(self):
        raise NotImplementedError()

class Checkbox:
    def paint(self):
        raise NotImplementedError()
```

### 2. **Concrete Products**
Specific implementations for each family.

```python
# Windows Family
class WindowsButton(Button):
    def paint(self):
        return "Windows Button"

class WindowsCheckbox(Checkbox):
    def paint(self):
        return "Windows Checkbox"

# Mac Family
class MacButton(Button):
    def paint(self):
        return "Mac Button"

class MacCheckbox(Checkbox):
    def paint(self):
        return "Mac Checkbox"
```

### 3. **Abstract Factory**
Interface for creating product families.

```python
class GUIFactory:
    def create_button(self) -> Button:
        raise NotImplementedError()

    def create_checkbox(self) -> Checkbox:
        raise NotImplementedError()
```

### 4. **Concrete Factories**
Create products for specific families.

```python
class WindowsFactory(GUIFactory):
    def create_button(self) -> Button:
        return WindowsButton()

    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()

class MacFactory(GUIFactory):
    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()
```

### 5. **Client**
Uses factories through abstract interface.

```python
class Application:
    def __init__(self, factory: GUIFactory):
        self.button = factory.create_button()
        self.checkbox = factory.create_checkbox()

    def render(self):
        self.button.paint()
        self.checkbox.paint()
```

---

## Product Families Concept

### What is a Product Family?

A **product family** is a set of related products designed to work together.

**Example: GUI Toolkit Families**

| Family   | Button         | Checkbox         | Scrollbar         |
|----------|---------------|------------------|-------------------|
| Windows  | WindowsButton | WindowsCheckbox  | WindowsScrollbar  |
| Mac      | MacButton     | MacCheckbox      | MacScrollbar      |
| Linux    | LinuxButton   | LinuxCheckbox    | LinuxScrollbar    |

**Key Point:** All products in a row are compatible and share the same visual style.

### Why Families Matter

❌ **Without families (mixing incompatible products):**
```python
# Mixing products from different families
button = WindowsButton()      # Windows style
checkbox = MacCheckbox()      # Mac style
scrollbar = LinuxScrollbar()  # Linux style
# Result: Inconsistent, unprofessional UI
```

✅ **With families (consistent products):**
```python
factory = WindowsFactory()
button = factory.create_button()      # Windows
checkbox = factory.create_checkbox()  # Windows
scrollbar = factory.create_scrollbar() # Windows
# Result: All components match perfectly
```

---

## Abstract Factory vs Factory Method

### Key Differences

| Aspect              | Factory Method            | Abstract Factory           |
|---------------------|--------------------------|---------------------------|
| **Purpose**         | Create ONE product       | Create FAMILY of products |
| **Scope**           | Single object            | Related objects           |
| **Complexity**      | Simpler                  | More complex              |
| **Focus**           | What to create           | How families work together|
| **Inheritance**     | One level (subclass)     | Two levels (factory + product) |
| **Use case**        | Different variations     | Complete product sets     |

### Factory Method Example

```python
# Creates ONE product type
class LogisticsFactory:
    def create_transport(self):
        raise NotImplementedError()

class RoadLogistics(LogisticsFactory):
    def create_transport(self):
        return Truck()  # Creates only trucks

class SeaLogistics(LogisticsFactory):
    def create_transport(self):
        return Ship()   # Creates only ships
```

**Returns:** Single product (Truck OR Ship)

### Abstract Factory Example

```python
# Creates FAMILY of products
class FurnitureFactory:
    def create_chair(self):
        raise NotImplementedError()

    def create_sofa(self):
        raise NotImplementedError()

    def create_table(self):
        raise NotImplementedError()

class ModernFactory(FurnitureFactory):
    def create_chair(self):
        return ModernChair()

    def create_sofa(self):
        return ModernSofa()

    def create_table(self):
        return ModernTable()
```

**Returns:** Family of products (Chair AND Sofa AND Table)

### When to Use Which?

**Use Factory Method when:**
- Creating variations of a single product
- Simple object creation
- Example: Different payment processors (Stripe, PayPal)

**Use Abstract Factory when:**
- Creating families of related products
- Products must be compatible
- Example: Complete UI themes (dark mode, light mode)

---

## Pattern Implementation Styles

### Style 1: Explicit Factories (Recommended)

```python
class GUIFactory:
    def create_button(self) -> Button:
        raise NotImplementedError()

class WindowsFactory(GUIFactory):
    def create_button(self) -> Button:
        return WindowsButton()

# Usage
factory = WindowsFactory()
button = factory.create_button()
```

**Pros:** Clear, explicit, easy to understand
**Cons:** More code for simple cases

### Style 2: Factory Registry

```python
class FactoryRegistry:
    factories = {}

    @classmethod
    def register(cls, name, factory):
        cls.factories[name] = factory

    @classmethod
    def get_factory(cls, name):
        return cls.factories[name]()

# Register factories
FactoryRegistry.register("windows", WindowsFactory)
FactoryRegistry.register("mac", MacFactory)

# Usage
factory = FactoryRegistry.get_factory("windows")
```

**Pros:** Dynamic factory selection
**Cons:** Runtime errors if factory not registered

### Style 3: Configuration-Based

```python
class Config:
    FACTORIES = {
        "windows": WindowsFactory,
        "mac": MacFactory,
        "linux": LinuxFactory
    }

    @classmethod
    def get_factory(cls, os_type):
        return cls.FACTORIES[os_type]()

# Usage (from config file)
os_type = config.get("os_type")
factory = Config.get_factory(os_type)
```

**Pros:** Easy configuration changes
**Cons:** Requires configuration management

---

## Common Use Cases

### 1. **Cross-Platform UI Frameworks**
```python
# React Native, Flutter, Qt
factory = get_platform_factory()  # iOS or Android
button = factory.create_button()
input = factory.create_input()
dialog = factory.create_dialog()
# All components match platform guidelines
```

### 2. **Theme Systems**
```python
# Light mode, Dark mode
theme_factory = get_theme_factory()  # Light or Dark
colors = theme_factory.create_colors()
fonts = theme_factory.create_fonts()
icons = theme_factory.create_icons()
# All elements match selected theme
```

### 3. **Database Abstraction**
```python
# Support multiple databases
db_factory = get_database_factory()  # MySQL, PostgreSQL, MongoDB
connection = db_factory.create_connection()
query_builder = db_factory.create_query_builder()
transaction = db_factory.create_transaction()
# All components work with same database
```

### 4. **Document Formats**
```python
# Export to different formats
format_factory = get_format_factory()  # PDF, HTML, Markdown
header = format_factory.create_header()
paragraph = format_factory.create_paragraph()
table = format_factory.create_table()
# All elements formatted consistently
```

### 5. **Game Asset Families**
```python
# Different art styles
asset_factory = get_asset_factory()  # Fantasy, SciFi, Horror
character = asset_factory.create_character()
weapon = asset_factory.create_weapon()
environment = asset_factory.create_environment()
# All assets match art style
```

### 6. **Payment Systems**
```python
# Different payment processors
payment_factory = get_payment_factory()  # Stripe, PayPal, Square
gateway = payment_factory.create_gateway()
validator = payment_factory.create_validator()
receipt = payment_factory.create_receipt()
# All components work together
```

---

## Best Practices

### ✅ DO:

1. **Use for related products**
   ```python
   # Good: Products are related and must match
   factory.create_button()
   factory.create_checkbox()
   factory.create_input()
   ```

2. **Return abstract types**
   ```python
   def create_button(self) -> Button:  # Return abstract type
       return WindowsButton()
   ```

3. **Use type hints**
   ```python
   class GUIFactory(ABC):
       @abstractmethod
       def create_button(self) -> Button:
           pass
   ```

4. **Name factories clearly**
   ```python
   # Good names
   WindowsGUIFactory
   ModernFurnitureFactory
   MySQLDatabaseFactory
   ```

5. **Keep families small**
   ```python
   # 3-7 products per family is ideal
   # More than 10 might be too complex
   ```

### ❌ DON'T:

1. **Don't use for unrelated products**
   ```python
   # Bad: Products aren't related
   factory.create_car()
   factory.create_pizza()
   factory.create_database()
   ```

2. **Don't mix products from different families**
   ```python
   # Bad: Mixing families manually
   button = windows_factory.create_button()
   checkbox = mac_factory.create_checkbox()  # Wrong!
   ```

3. **Don't make factories too large**
   ```python
   # Bad: Too many creation methods
   class HugeFactory:
       def create_product1(self): pass
       def create_product2(self): pass
       # ... 50 more methods
   ```

4. **Don't use for simple cases**
   ```python
   # Overkill: Only one product type
   class SimpleFactory:
       def create_widget(self):  # Just use Factory Method
           pass
   ```

---

## Real-World Examples

### Python Libraries

**Django Database Backends**
```python
# Django uses Abstract Factory for database backends
connection = connections['default']  # Factory selection
cursor = connection.cursor()         # Product from family
operations = connection.ops          # Another product
# All work with same database
```

**SQLAlchemy Dialects**
```python
# Different SQL dialects
engine = create_engine('postgresql://...')  # Factory
connection = engine.connect()               # Product
metadata = MetaData()                       # Product
# All compatible with PostgreSQL
```

### GUI Frameworks

**Qt/PyQt**
```python
# Platform-specific widgets
app = QApplication([])
style = app.style()  # Factory for platform
button = QPushButton()
checkbox = QCheckBox()
# All use platform-native style
```

**Tkinter Themed Widgets**
```python
# Themed widget sets
style = ttk.Style()
style.theme_use('clam')  # Factory selection
button = ttk.Button()
entry = ttk.Entry()
# All use 'clam' theme
```

### Other Languages

**Java Swing Look and Feel**
```java
// Change entire UI appearance
UIManager.setLookAndFeel("com.sun.java.swing.plaf.windows.WindowsLookAndFeel");
JButton button = new JButton();
JCheckBox checkbox = new JCheckBox();
// All components use Windows L&F
```

**C# .NET Providers**
```csharp
// Database provider factories
DbProviderFactory factory = DbProviderFactories.GetFactory("System.Data.SqlClient");
DbConnection connection = factory.CreateConnection();
DbCommand command = factory.CreateCommand();
// All work with SQL Server
```

---

## Advantages

✅ **Family Consistency** - Products guaranteed to work together
✅ **Isolation** - Hides concrete classes from client code
✅ **Easy Switching** - Change entire family by changing factory
✅ **Single Responsibility** - Separates product creation from use
✅ **Open/Closed** - Add new families without changing existing code
✅ **Type Safety** - Compile-time checking (with type hints)
✅ **Testability** - Easy to mock entire product families

---

## Disadvantages

❌ **Complexity** - More interfaces and classes than simple factory
❌ **Rigidity** - Hard to add new product types to existing families
❌ **Overkill** - Too heavy for simple object creation
❌ **Code Volume** - Lots of boilerplate code
❌ **Learning Curve** - More complex than other creational patterns

**When NOT to use:**
- Only one product type needed
- Products don't need to be compatible
- Simple object creation sufficient
- Few variations in products

---

## Adding New Products to Families

### Challenge: Adding new product type

If you need to add a new product type (e.g., Scrollbar to GUI), you must:

1. Create abstract product interface
2. Create concrete products for ALL families
3. Update ALL factory interfaces
4. Update ALL concrete factories

**Example:**

```python
# Adding Scrollbar to existing GUI factories

# Step 1: Abstract product
class Scrollbar:
    def scroll(self):
        raise NotImplementedError()

# Step 2: Concrete products for EACH family
class WindowsScrollbar(Scrollbar):
    def scroll(self):
        return "Windows scrollbar"

class MacScrollbar(Scrollbar):
    def scroll(self):
        return "Mac scrollbar"

class LinuxScrollbar(Scrollbar):
    def scroll(self):
        return "Linux scrollbar"

# Step 3 & 4: Update ALL factories
class GUIFactory:
    def create_scrollbar(self) -> Scrollbar:  # New method
        raise NotImplementedError()

class WindowsFactory(GUIFactory):
    def create_scrollbar(self) -> Scrollbar:
        return WindowsScrollbar()

class MacFactory(GUIFactory):
    def create_scrollbar(self) -> Scrollbar:
        return MacScrollbar()
```

**This is the biggest drawback** - changing the abstract factory affects ALL concrete factories.

---

## Abstract Factory + Other Patterns

### With Singleton

```python
class WindowsFactory(GUIFactory):
    _instance = None

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance
```

Ensures only one factory instance exists.

### With Factory Method

```python
class Application:
    def create_factory(self):
        # Factory Method to choose Abstract Factory
        if platform.system() == "Windows":
            return WindowsFactory()
        elif platform.system() == "Darwin":
            return MacFactory()
        return LinuxFactory()
```

Use Factory Method to select which Abstract Factory to use.

### With Builder

```python
class UIBuilder:
    def __init__(self, factory: GUIFactory):
        self.factory = factory
        self.components = []

    def add_button(self):
        self.components.append(self.factory.create_button())
        return self

    def add_input(self):
        self.components.append(self.factory.create_input())
        return self

    def build(self):
        return self.components
```

Use Abstract Factory products in Builder pattern.

### With Prototype

```python
class PrototypeFactory(GUIFactory):
    def __init__(self):
        self.button_prototype = WindowsButton()
        self.checkbox_prototype = WindowsCheckbox()

    def create_button(self):
        return copy.deepcopy(self.button_prototype)

    def create_checkbox(self):
        return copy.deepcopy(self.checkbox_prototype)
```

Clone prototypes instead of creating new instances.

---

## Testing with Abstract Factory

### Benefit: Easy Mocking

```python
class MockFactory(GUIFactory):
    """Mock factory for testing"""
    def create_button(self):
        return MockButton()

    def create_checkbox(self):
        return MockCheckbox()

class MockButton(Button):
    def __init__(self):
        self.clicked = False

    def paint(self):
        return "Mock button"

    def click(self):
        self.clicked = True

# Test
def test_application():
    factory = MockFactory()
    app = Application(factory)
    button = app.button
    button.click()
    assert button.clicked == True
```

### Benefit: Test Different Families

```python
def test_all_platforms():
    """Test application works with all platforms"""
    factories = [
        WindowsFactory(),
        MacFactory(),
        LinuxFactory()
    ]

    for factory in factories:
        app = Application(factory)
        # Test common functionality
        assert app.button is not None
        assert app.checkbox is not None
```

---

## Quick Reference

| Aspect              | Abstract Factory Pattern                    |
|---------------------|---------------------------------------------|
| **Type**            | Creational                                  |
| **Intent**          | Create families of related objects          |
| **Use when**        | Products must be compatible, work together  |
| **Key feature**     | Multiple factories, multiple products       |
| **Benefits**        | Consistency, isolation, easy family swap    |
| **Drawbacks**       | Complex, hard to add new product types      |
| **Also known as**   | Kit                                         |

---

## Summary

The Abstract Factory Pattern is essential for:
- ✅ Creating families of related products
- ✅ Ensuring product compatibility
- ✅ Supporting multiple product variations
- ✅ Isolating concrete implementations
- ✅ Enabling runtime factory selection

**Key Insight:** Abstract Factory doesn't just create objects - it creates families of objects that are designed to work together. It's the difference between buying random furniture pieces (Factory Method) and buying a complete matching room set (Abstract Factory).

**Remember:**
- **Factory Method** = Creates ONE type of product
- **Abstract Factory** = Creates FAMILIES of products

Start with `abstract_factory_01_basic.py` and work your way through the examples!
