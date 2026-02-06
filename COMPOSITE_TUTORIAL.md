# Composite Pattern Tutorial

## Table of Contents
1. [Introduction](#introduction)
2. [Pattern Structure](#pattern-structure)
3. [When to Use](#when-to-use)
4. [Implementation Guide](#implementation-guide)
5. [Tree Structures and Traversal](#tree-structures-and-traversal)
6. [Real-World Examples](#real-world-examples)
7. [Composite vs Decorator](#composite-vs-decorator)
8. [Best Practices](#best-practices)
9. [Common Pitfalls](#common-pitfalls)
10. [Advanced Techniques](#advanced-techniques)

---

## Introduction

The **Composite Pattern** is a structural design pattern that lets you compose objects into tree structures to represent part-whole hierarchies. The key innovation is that it allows clients to treat individual objects and compositions of objects uniformly through a common interface.

### Problem It Solves

Imagine you're building a graphics editor. You have simple shapes (circles, rectangles) and groups of shapes. You want to:
- Move a single shape OR an entire group with the same operation
- Calculate the area of one shape OR a group of shapes
- Draw one shape OR recursively draw all shapes in a group

Without the Composite pattern, you'd need lots of conditional logic checking "is this a single shape or a group?" The Composite pattern eliminates this by ensuring both implement the same interface.

### Key Benefits

1. **Uniform Treatment**: Same interface for individual objects (leaves) and compositions (composites)
2. **Recursive Composition**: Build complex tree structures from simple components
3. **Simplified Client Code**: No need to distinguish between leaves and composites
4. **Easy Extension**: Add new component types without changing existing code
5. **Natural Tree Representation**: Perfect for hierarchical data (file systems, org charts, UI widgets)

---

## Pattern Structure

### UML Diagram

```
         ┌─────────────────┐
         │   Component     │ (Abstract)
         ├─────────────────┤
         │ + operation()   │
         │ + add()         │
         │ + remove()      │
         │ + getChild()    │
         └─────────────────┘
                △
                │
        ┌───────┴───────┐
        │               │
┌───────┴────────┐ ┌───┴──────────────┐
│     Leaf       │ │    Composite     │
├────────────────┤ ├──────────────────┤
│ + operation()  │ │ - children       │
└────────────────┘ │ + operation()    │
                   │ + add()          │
                   │ + remove()       │
                   │ + getChild()     │
                   └──────────────────┘
```

### Core Components

1. **Component** (Abstract Base Class)
   - Declares interface for all objects in the composition
   - Provides default implementations (often raising NotImplementedError)
   - Defines operations that work on both leaves and composites

2. **Leaf** (Individual Object)
   - Represents objects that have no children
   - Implements the Component interface
   - Forms the "end nodes" of the tree structure

3. **Composite** (Container Object)
   - Represents objects that can have children
   - Implements the Component interface
   - Stores child components (leaves and other composites)
   - Delegates operations to children recursively

### Python Implementation Template

```python
from abc import ABC, abstractmethod
from typing import List

class Component(ABC):
    """Abstract base class for all components."""

    @abstractmethod
    def operation(self) -> str:
        """Primary operation that all components support."""
        pass

    # Default implementations for composite operations
    def add(self, component: 'Component') -> None:
        raise NotImplementedError("Cannot add to leaf")

    def remove(self, component: 'Component') -> None:
        raise NotImplementedError("Cannot remove from leaf")

    def get_children(self) -> List['Component']:
        raise NotImplementedError("Leaf has no children")


class Leaf(Component):
    """Leaf component - cannot have children."""

    def operation(self) -> str:
        return "Leaf"


class Composite(Component):
    """Composite component - can have children."""

    def __init__(self):
        self._children: List[Component] = []

    def add(self, component: Component) -> None:
        self._children.append(component)

    def remove(self, component: Component) -> None:
        self._children.remove(component)

    def get_children(self) -> List[Component]:
        return self._children.copy()

    def operation(self) -> str:
        # Recursively call operation on all children
        results = [child.operation() for child in self._children]
        return f"Composite({', '.join(results)})"
```

---

## When to Use

### Use the Composite Pattern When:

1. **You have hierarchical data** that forms a tree structure
   - File systems (files and folders)
   - Organization charts (employees and departments)
   - UI component trees (widgets in containers)
   - Document structures (sections, paragraphs, text)

2. **You want uniform treatment** of individual and composite objects
   - Same operations work on both leaves and composites
   - Client code doesn't need to distinguish between types
   - Operations cascade through the tree automatically

3. **You need recursive operations** on tree structures
   - Calculate total (size, cost, count)
   - Search through hierarchy
   - Apply transformations recursively
   - Traverse and display tree structure

4. **You want to simplify client code**
   - Eliminate conditional logic checking object types
   - Treat complex compositions as single objects
   - Add new component types without affecting clients

### Don't Use When:

1. **Relationships aren't hierarchical** - Use other patterns for:
   - Many-to-many relationships (not tree-like)
   - Flat collections with no nesting
   - Graph structures with cycles

2. **Operations differ significantly** between leaves and composites
   - If leaf and composite operations are fundamentally different
   - When uniform interface doesn't make sense

3. **Type safety is critical**
   - When you need to distinguish leaf from composite at compile time
   - Consider Visitor pattern for type-safe operations

---

## Implementation Guide

### Step-by-Step Implementation

#### Step 1: Define the Component Interface

```python
from abc import ABC, abstractmethod
from typing import List

class FileSystemComponent(ABC):
    """Common interface for files and folders."""

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def get_size(self) -> int:
        """Get size in KB."""
        pass

    @abstractmethod
    def display(self, indent: int = 0) -> None:
        """Display the structure."""
        pass

    # Composite operations with default implementations
    def add(self, component: 'FileSystemComponent') -> None:
        raise NotImplementedError("Cannot add to file")

    def remove(self, component: 'FileSystemComponent') -> None:
        raise NotImplementedError("Cannot remove from file")
```

#### Step 2: Implement the Leaf Class

```python
class File(FileSystemComponent):
    """Leaf - represents individual files."""

    def __init__(self, name: str, size: int):
        super().__init__(name)
        self._size = size

    def get_size(self) -> int:
        """Return file size."""
        return self._size

    def display(self, indent: int = 0) -> None:
        """Display file."""
        print(f"{'  ' * indent}📄 {self.name} ({self._size} KB)")
```

#### Step 3: Implement the Composite Class

```python
class Folder(FileSystemComponent):
    """Composite - represents folders containing files and other folders."""

    def __init__(self, name: str):
        super().__init__(name)
        self._children: List[FileSystemComponent] = []

    def add(self, component: FileSystemComponent) -> None:
        """Add a file or folder."""
        self._children.append(component)

    def remove(self, component: FileSystemComponent) -> None:
        """Remove a file or folder."""
        self._children.remove(component)

    def get_size(self) -> int:
        """Calculate total size recursively."""
        return sum(child.get_size() for child in self._children)

    def display(self, indent: int = 0) -> None:
        """Display folder structure recursively."""
        print(f"{'  ' * indent}📁 {self.name}/ ({self.get_size()} KB)")
        for child in self._children:
            child.display(indent + 1)
```

#### Step 4: Use the Composite Structure

```python
# Create files (leaves)
readme = File("README.md", 5)
main_py = File("main.py", 15)
test_py = File("test.py", 10)

# Create folders (composites)
root = Folder("project")
src = Folder("src")
tests = Folder("tests")

# Build the tree
src.add(main_py)
tests.add(test_py)
root.add(readme)
root.add(src)
root.add(tests)

# Use uniform interface
root.display()
# Output:
# 📁 project/ (30 KB)
#   📄 README.md (5 KB)
#   📁 src/ (15 KB)
#     📄 main.py (15 KB)
#   📁 tests/ (10 KB)
#     📄 test.py (10 KB)

print(f"Total size: {root.get_size()} KB")  # Works on composite
print(f"File size: {main_py.get_size()} KB")  # Works on leaf
```

---

## Tree Structures and Traversal

### Understanding Tree Structure

The Composite pattern naturally creates a tree structure:

```
            Root (Composite)
           /      |      \
          /       |       \
      Leaf1   Composite2  Leaf2
                  /  \
                 /    \
              Leaf3  Leaf4
```

### Traversal Patterns

#### 1. Depth-First Traversal (Pre-order)

Process parent before children - most common in Composite pattern:

```python
def display(self, indent: int = 0) -> None:
    # Process self first (pre-order)
    print(f"{'  ' * indent}{self.name}")

    # Then process children
    for child in self._children:
        child.display(indent + 1)
```

#### 2. Depth-First Traversal (Post-order)

Process children before parent - useful for bottom-up calculations:

```python
def get_size(self) -> int:
    # Process children first (post-order)
    total = sum(child.get_size() for child in self._children)

    # Then process self
    return total + self._own_size
```

#### 3. Breadth-First Traversal

Process level by level - useful for level-aware operations:

```python
def breadth_first_display(self) -> None:
    from collections import deque

    queue = deque([(self, 0)])  # (component, level)
    current_level = 0

    while queue:
        component, level = queue.popleft()

        if level > current_level:
            print()  # New level
            current_level = level

        print(f"{'  ' * level}{component.name}", end=" ")

        # Add children to queue
        if isinstance(component, Composite):
            for child in component.get_children():
                queue.append((child, level + 1))
```

#### 4. Visitor Pattern for Complex Traversal

For operations that need type-specific behavior:

```python
class ComponentVisitor(ABC):
    @abstractmethod
    def visit_leaf(self, leaf: Leaf) -> None:
        pass

    @abstractmethod
    def visit_composite(self, composite: Composite) -> None:
        pass

class Component(ABC):
    @abstractmethod
    def accept(self, visitor: ComponentVisitor) -> None:
        pass

class Leaf(Component):
    def accept(self, visitor: ComponentVisitor) -> None:
        visitor.visit_leaf(self)

class Composite(Component):
    def accept(self, visitor: ComponentVisitor) -> None:
        visitor.visit_composite(self)
        for child in self._children:
            child.accept(visitor)
```

### Recursive Operations Examples

#### Aggregation (Sum, Count, Max)

```python
def get_total_size(self) -> int:
    """Sum of all child sizes."""
    return sum(child.get_size() for child in self._children)

def count_files(self) -> int:
    """Count all files recursively."""
    count = 0
    for child in self._children:
        if isinstance(child, File):
            count += 1
        else:
            count += child.count_files()
    return count

def get_max_depth(self) -> int:
    """Find maximum depth of tree."""
    if not self._children:
        return 0
    return 1 + max(child.get_max_depth() for child in self._children)
```

#### Search and Filter

```python
def search(self, name: str) -> List[Component]:
    """Search recursively for components by name."""
    results = []

    # Check self
    if name.lower() in self.name.lower():
        results.append(self)

    # Search children
    for child in self._children:
        results.extend(child.search(name))

    return results

def filter_by_type(self, component_type: type) -> List[Component]:
    """Filter components by type."""
    results = []

    if isinstance(self, component_type):
        results.append(self)

    for child in self._children:
        if isinstance(child, Composite):
            results.extend(child.filter_by_type(component_type))
        elif isinstance(child, component_type):
            results.append(child)

    return results
```

#### Transformation

```python
def apply_to_all(self, operation) -> None:
    """Apply operation to all components."""
    operation(self)

    for child in self._children:
        if isinstance(child, Composite):
            child.apply_to_all(operation)
        else:
            operation(child)

# Example usage:
def double_size(component):
    if hasattr(component, 'size'):
        component.size *= 2

root.apply_to_all(double_size)
```

---

## Real-World Examples

### Example 1: File System (See composite_01_basic.py)

**Domain**: Operating system file structure
**Leaves**: Files
**Composites**: Folders/Directories

**Key Operations**:
- `get_size()`: Calculate total size recursively
- `display()`: Show tree structure with indentation
- `search()`: Find files/folders by name
- `count_files()`: Count total files in hierarchy

**Use Case**: File managers, backup systems, disk analyzers

---

### Example 2: Graphics System (See composite_02_graphics.py)

**Domain**: Vector graphics and drawing applications
**Leaves**: Circle, Rectangle, Line, etc.
**Composites**: GraphicGroup

**Key Operations**:
- `draw()`: Render individual shapes or entire groups
- `move()`: Translate shapes by delta
- `get_bounds()`: Calculate bounding box
- `scale()`: Resize shapes proportionally

**Use Case**: Adobe Illustrator, Inkscape, game engines, CAD software

---

### Example 3: Organization Chart (See composite_03_organization.py)

**Domain**: Company organizational hierarchy
**Leaves**: Individual Contributors (Employees)
**Composites**: Managers, Departments

**Key Operations**:
- `get_total_salary()`: Calculate payroll costs
- `get_headcount()`: Count employees
- `display()`: Show org chart structure
- `find_by_name()`: Search for employees

**Use Case**: HR systems, org chart tools, resource planning

---

### Example 4: Menu System (Exercise - See composite_05_exercise.py)

**Domain**: Restaurant menu
**Leaves**: MenuItem (individual dishes)
**Composites**: Menu, SubMenu (categories)

**Key Operations**:
- `print()`: Display menu structure
- `get_price()`: Calculate total/individual price
- `get_vegetarian_items()`: Filter by attribute
- `search()`: Find items by name

**Use Case**: Restaurant POS systems, online ordering

---

### Example 5: UI Component Tree

**Domain**: Graphical User Interface
**Leaves**: Button, Label, TextBox, etc.
**Composites**: Panel, Container, Window

```python
class UIComponent(ABC):
    @abstractmethod
    def render(self) -> None:
        pass

    @abstractmethod
    def handle_event(self, event) -> bool:
        pass

class Button(UIComponent):
    def render(self) -> None:
        print(f"[{self.label}]")

    def handle_event(self, event) -> bool:
        if event.type == "click":
            self.on_click()
            return True
        return False

class Panel(UIComponent):
    def __init__(self):
        self._children: List[UIComponent] = []

    def render(self) -> None:
        print("┌" + "─" * 30 + "┐")
        for child in self._children:
            child.render()
        print("└" + "─" * 30 + "┘")

    def handle_event(self, event) -> bool:
        # Propagate event to children
        for child in self._children:
            if child.handle_event(event):
                return True
        return False
```

**Use Case**: Swing, JavaFX, Qt, web component trees (DOM)

---

## Composite vs Decorator

Both Composite and Decorator are structural patterns that involve recursive composition, but they serve different purposes.

### Key Differences

| Aspect | Composite | Decorator |
|--------|-----------|-----------|
| **Purpose** | Represent part-whole hierarchies | Add responsibilities dynamically |
| **Structure** | Tree (one-to-many) | Chain (one-to-one) |
| **Intent** | Treat groups uniformly | Enhance behavior without subclassing |
| **Children** | Multiple children | Single wrapped component |
| **Focus** | Structure and aggregation | Behavior and enhancement |

### Visual Comparison

**Composite Pattern** (Tree Structure):
```
        Composite
       /    |    \
      /     |     \
   Leaf  Composite Leaf
          /   \
         /     \
      Leaf    Leaf
```

**Decorator Pattern** (Chain/Wrapper):
```
Decorator A
    ↓ wraps
Decorator B
    ↓ wraps
Decorator C
    ↓ wraps
Core Component
```

### Code Comparison

#### Composite Example

```python
# Composite - represents a collection
class Folder(Component):
    def __init__(self):
        self._children = []  # Multiple children

    def get_size(self):
        # Aggregate from multiple children
        return sum(child.get_size() for child in self._children)

    def add(self, component):
        self._children.append(component)

# Usage: Build trees
folder = Folder()
folder.add(File("a.txt", 10))
folder.add(File("b.txt", 20))
subfolder = Folder()
subfolder.add(File("c.txt", 15))
folder.add(subfolder)  # Nested structure
```

#### Decorator Example

```python
# Decorator - wraps a single component
class CompressedFile(FileDecorator):
    def __init__(self, wrapped: File):
        self._wrapped = wrapped  # Single wrapped component

    def get_size(self):
        # Enhance behavior of wrapped component
        return self._wrapped.get_size() // 2  # Compressed size

# Usage: Chain decorators
file = File("data.txt", 100)
compressed = CompressedFile(file)
encrypted = EncryptedFile(compressed)  # Chain wrappers
```

### When to Use Which

**Use Composite When**:
- You need to represent hierarchical structures (trees)
- You want to treat individual and groups uniformly
- You're aggregating results from multiple children
- Examples: File systems, org charts, UI component trees

**Use Decorator When**:
- You want to add responsibilities to individual objects
- You need flexible enhancement without subclassing
- You're enhancing behavior, not aggregating structure
- Examples: Adding compression, encryption, logging, caching

### Can They Work Together?

Yes! You can combine both patterns:

```python
# Composite for structure
class Folder(Component):
    def __init__(self):
        self._children = []

    def get_size(self):
        return sum(child.get_size() for child in self._children)

# Decorator for enhancement
class CompressedFolder(FolderDecorator):
    def __init__(self, folder: Folder):
        self._folder = folder

    def get_size(self):
        return self._folder.get_size() // 2  # Compress entire folder

# Usage: Decorate a composite
folder = Folder()
folder.add(File("a.txt", 100))
folder.add(File("b.txt", 200))

compressed_folder = CompressedFolder(folder)
print(compressed_folder.get_size())  # 150 (compressed)
```

### Summary Table

| Scenario | Pattern |
|----------|---------|
| File system with folders and files | Composite |
| Adding encryption to files | Decorator |
| Organization chart | Composite |
| Adding logging to any component | Decorator |
| Graphics with grouped shapes | Composite |
| Adding border/shadow to shapes | Decorator |
| Menu with submenus | Composite |
| Adding cost calculation to menu items | Could use either |

---

## Best Practices

### 1. Design Decisions

#### Where to Place Composite Operations

**Option A: In Component Interface (Traditional)**
```python
class Component(ABC):
    def add(self, component: 'Component') -> None:
        raise NotImplementedError()  # Fails for leaves

# Pro: Simple, uniform interface
# Con: Leaves inherit methods they can't use
```

**Option B: Only in Composite (Type-Safe)**
```python
class Component(ABC):
    pass  # No add/remove

class Composite(Component):
    def add(self, component: Component) -> None:
        self._children.append(component)

# Pro: Type-safe, leaves don't have invalid methods
# Con: Need to check types in client code
```

**Recommendation**: Use Option A for simplicity, Option B when type safety is critical.

---

### 2. Child Management

#### Safe Child Manipulation

```python
class Composite(Component):
    def __init__(self):
        self._children: List[Component] = []

    def add(self, component: Component) -> None:
        """Add child, preventing duplicates."""
        if component not in self._children:
            self._children.append(component)

    def remove(self, component: Component) -> None:
        """Safely remove child."""
        try:
            self._children.remove(component)
        except ValueError:
            pass  # Component not in list, ignore

    def get_children(self) -> List[Component]:
        """Return copy to prevent external modification."""
        return self._children.copy()
```

#### Parent Tracking (Optional)

```python
class Component(ABC):
    def __init__(self):
        self._parent: Optional[Component] = None

    def set_parent(self, parent: Optional[Component]) -> None:
        self._parent = parent

    def get_parent(self) -> Optional[Component]:
        return self._parent

class Composite(Component):
    def add(self, component: Component) -> None:
        self._children.append(component)
        component.set_parent(self)  # Track parent

    def remove(self, component: Component) -> None:
        self._children.remove(component)
        component.set_parent(None)  # Clear parent
```

---

### 3. Performance Optimization

#### Cache Expensive Calculations

```python
class Composite(Component):
    def __init__(self):
        self._children = []
        self._cached_size = None

    def add(self, component: Component) -> None:
        self._children.append(component)
        self._invalidate_cache()

    def remove(self, component: Component) -> None:
        self._children.remove(component)
        self._invalidate_cache()

    def get_size(self) -> int:
        if self._cached_size is None:
            self._cached_size = sum(c.get_size() for c in self._children)
        return self._cached_size

    def _invalidate_cache(self) -> None:
        self._cached_size = None
        # Propagate invalidation to parent
        if self._parent:
            self._parent._invalidate_cache()
```

---

### 4. Thread Safety

#### Lock-Protected Modifications

```python
import threading

class ThreadSafeComposite(Component):
    def __init__(self):
        self._children = []
        self._lock = threading.RLock()

    def add(self, component: Component) -> None:
        with self._lock:
            self._children.append(component)

    def remove(self, component: Component) -> None:
        with self._lock:
            self._children.remove(component)

    def operation(self):
        with self._lock:
            # Safe iteration over children
            children_copy = self._children.copy()

        # Operate on copy outside lock
        return [child.operation() for child in children_copy]
```

---

### 5. Error Handling

#### Graceful Failure

```python
class Composite(Component):
    def operation(self):
        results = []
        errors = []

        for child in self._children:
            try:
                results.append(child.operation())
            except Exception as e:
                errors.append((child, e))
                # Log error but continue processing
                print(f"Error processing {child}: {e}")

        if errors:
            # Handle partial failure appropriately
            raise CompositeOperationError(results, errors)

        return results
```

---

### 6. Validation

#### Prevent Invalid Trees

```python
class Composite(Component):
    def add(self, component: Component) -> None:
        # Prevent cycles
        if self._would_create_cycle(component):
            raise ValueError("Cannot add component: would create cycle")

        # Prevent self-reference
        if component is self:
            raise ValueError("Cannot add component to itself")

        self._children.append(component)

    def _would_create_cycle(self, component: Component) -> bool:
        """Check if adding component would create a cycle."""
        if not isinstance(component, Composite):
            return False

        # Check if self is descendant of component
        current = self
        while current:
            if current is component:
                return True
            current = current.get_parent() if hasattr(current, 'get_parent') else None

        return False
```

---

## Common Pitfalls

### 1. Over-Complicating Leaf Classes

**Problem**: Adding composite operations to leaves unnecessarily.

**Bad**:
```python
class File(Component):
    def add(self, component):
        # Complex logic to simulate having children
        if not hasattr(self, '_children'):
            self._children = []
        self._children.append(component)
```

**Good**:
```python
class File(Component):
    def add(self, component):
        raise NotImplementedError("Cannot add to a file")
```

---

### 2. Forgetting to Handle Empty Composites

**Problem**: Operations fail on empty composites.

**Bad**:
```python
def get_size(self):
    return sum(child.get_size() for child in self._children)  # Works

def get_max_size(self):
    return max(child.get_size() for child in self._children)  # ValueError if empty!
```

**Good**:
```python
def get_max_size(self):
    if not self._children:
        return 0
    return max(child.get_size() for child in self._children)
```

---

### 3. Type Checking in Operations

**Problem**: Checking types defeats the purpose of the pattern.

**Bad**:
```python
def process(component):
    if isinstance(component, Leaf):
        # Leaf-specific logic
        return component.leaf_operation()
    elif isinstance(component, Composite):
        # Composite-specific logic
        return sum(process(c) for c in component.get_children())
```

**Good**:
```python
def process(component):
    # Same operation works for both
    return component.operation()
```

---

### 4. Inefficient Recursive Operations

**Problem**: Recalculating expensive operations repeatedly.

**Bad**:
```python
def display(self):
    print(f"{self.name}: {self.get_size()} KB")  # Recalculates every time!
    for child in self._children:
        child.display()
```

**Good**:
```python
def display(self):
    size = self.get_size()  # Calculate once
    print(f"{self.name}: {size} KB")
    for child in self._children:
        child.display()
```

Or use caching (see Best Practices).

---

### 5. Modifying Collection During Iteration

**Problem**: Changing children while iterating causes errors.

**Bad**:
```python
def remove_empty_folders(self):
    for child in self._children:
        if isinstance(child, Folder) and not child._children:
            self.remove(child)  # Modifies list during iteration!
```

**Good**:
```python
def remove_empty_folders(self):
    # Iterate over copy
    for child in self._children[:]:
        if isinstance(child, Folder) and not child._children:
            self.remove(child)
```

---

## Advanced Techniques

### 1. Iterator Pattern Integration

Make composites iterable:

```python
class Composite(Component):
    def __iter__(self):
        """Iterate over children."""
        return iter(self._children)

    def __len__(self):
        """Get child count."""
        return len(self._children)

    def __getitem__(self, index):
        """Access child by index."""
        return self._children[index]

# Usage:
for child in folder:
    print(child.name)

print(f"Children: {len(folder)}")
print(f"First child: {folder[0].name}")
```

---

### 2. Visitor Pattern for Type-Specific Operations

When you need different behavior for leaves vs composites:

```python
class ComponentVisitor(ABC):
    @abstractmethod
    def visit_leaf(self, leaf: Leaf):
        pass

    @abstractmethod
    def visit_composite(self, composite: Composite):
        pass

class Component(ABC):
    @abstractmethod
    def accept(self, visitor: ComponentVisitor):
        pass

class SizeCalculatorVisitor(ComponentVisitor):
    def __init__(self):
        self.total_size = 0

    def visit_leaf(self, leaf: Leaf):
        self.total_size += leaf.size

    def visit_composite(self, composite: Composite):
        for child in composite:
            child.accept(self)

# Usage:
visitor = SizeCalculatorVisitor()
root.accept(visitor)
print(f"Total size: {visitor.total_size}")
```

---

### 3. Flyweight Pattern for Shared Data

Share common data among many components:

```python
class FileType:
    """Flyweight: shared file type data."""
    def __init__(self, extension: str, icon: str, handler):
        self.extension = extension
        self.icon = icon
        self.handler = handler

class FileTypeFactory:
    _types = {}

    @classmethod
    def get_type(cls, extension: str):
        if extension not in cls._types:
            # Create shared type objects
            if extension == ".py":
                cls._types[extension] = FileType(".py", "🐍", PythonHandler())
            elif extension == ".txt":
                cls._types[extension] = FileType(".txt", "📄", TextHandler())
        return cls._types[extension]

class File(Component):
    def __init__(self, name: str, size: int):
        self.name = name
        self.size = size
        # Share type information
        ext = name[name.rfind('.'):]
        self._type = FileTypeFactory.get_type(ext)
```

---

### 4. Memento Pattern for Undo/Redo

Save and restore composite state:

```python
class CompositeMemento:
    """Memento: stores composite state."""
    def __init__(self, children: List[Component]):
        self._children = children.copy()

    def get_state(self):
        return self._children.copy()

class Composite(Component):
    def create_memento(self) -> CompositeMemento:
        """Create snapshot of current state."""
        return CompositeMemento(self._children)

    def restore_memento(self, memento: CompositeMemento):
        """Restore from snapshot."""
        self._children = memento.get_state()

class CompositeHistory:
    """Caretaker: manages undo/redo."""
    def __init__(self, composite: Composite):
        self.composite = composite
        self.history = []
        self.current = -1

    def save(self):
        # Remove any "future" history
        self.history = self.history[:self.current + 1]
        self.history.append(self.composite.create_memento())
        self.current += 1

    def undo(self):
        if self.current > 0:
            self.current -= 1
            self.composite.restore_memento(self.history[self.current])

    def redo(self):
        if self.current < len(self.history) - 1:
            self.current += 1
            self.composite.restore_memento(self.history[self.current])
```

---

### 5. Double Dispatch for Multi-Type Operations

Handle operations between different component types:

```python
class Component(ABC):
    @abstractmethod
    def interact_with(self, other: 'Component'):
        pass

    @abstractmethod
    def interact_with_leaf(self, leaf: 'Leaf'):
        pass

    @abstractmethod
    def interact_with_composite(self, composite: 'Composite'):
        pass

class Leaf(Component):
    def interact_with(self, other: Component):
        return other.interact_with_leaf(self)

    def interact_with_leaf(self, leaf: Leaf):
        return "Leaf-Leaf interaction"

    def interact_with_composite(self, composite: Composite):
        return "Leaf-Composite interaction"

class Composite(Component):
    def interact_with(self, other: Component):
        return other.interact_with_composite(self)

    def interact_with_leaf(self, leaf: Leaf):
        return "Composite-Leaf interaction"

    def interact_with_composite(self, composite: Composite):
        return "Composite-Composite interaction"
```

---

### 6. Lazy Loading for Large Trees

Load children on-demand:

```python
class LazyFolder(Component):
    def __init__(self, name: str, path: str):
        self.name = name
        self.path = path
        self._children = None  # Not loaded yet

    def _load_children(self):
        """Load children from disk/database only when needed."""
        if self._children is None:
            self._children = []
            # Load from disk/database
            for item in os.listdir(self.path):
                full_path = os.path.join(self.path, item)
                if os.path.isdir(full_path):
                    self._children.append(LazyFolder(item, full_path))
                else:
                    size = os.path.getsize(full_path)
                    self._children.append(File(item, size))

    def get_children(self):
        self._load_children()  # Load if not already loaded
        return self._children

    def get_size(self):
        self._load_children()
        return sum(child.get_size() for child in self._children)
```

---

## Summary

### Key Takeaways

1. **Purpose**: Compose objects into tree structures; treat individuals and compositions uniformly
2. **Structure**: Component interface → Leaf (no children) + Composite (has children)
3. **Benefits**: Uniform treatment, recursive operations, simplified client code
4. **Use When**: Hierarchical data, part-whole relationships, need recursive operations
5. **Avoid When**: Not hierarchical, operations differ significantly, type safety critical

### Implementation Checklist

- [ ] Define Component interface with common operations
- [ ] Implement Leaf class for atomic objects
- [ ] Implement Composite class with child management
- [ ] Ensure operations work recursively
- [ ] Handle edge cases (empty composites, null checks)
- [ ] Consider caching for performance
- [ ] Add proper error handling
- [ ] Document tree structure expectations

### Related Patterns

- **Iterator**: Traverse composite structures
- **Visitor**: Add operations without changing classes
- **Decorator**: Similar structure, different intent (enhance vs compose)
- **Chain of Responsibility**: Can use composite structure for forwarding
- **Flyweight**: Share common data among many components

### Further Reading

- Gang of Four "Design Patterns" book (original source)
- "Head First Design Patterns" (accessible examples)
- Martin Fowler's "Patterns of Enterprise Application Architecture"

---

## Practice Exercises

1. **File System** (composite_01_basic.py)
   - Implement files and folders with size calculation
   - Add search functionality
   - Add statistics (file count, largest file)

2. **Graphics System** (composite_02_graphics.py)
   - Create shapes (circle, rectangle, line)
   - Group shapes into composites
   - Implement move, scale, get bounds operations

3. **Organization Chart** (composite_03_organization.py)
   - Model employees and managers
   - Calculate total salary, headcount
   - Search and restructuring operations

4. **Menu System** (composite_05_exercise.py)
   - Implement restaurant menu with categories
   - Calculate prices, find vegetarian items
   - Bonus: Add allergens, combo meals, portion sizes

---

**End of Tutorial**

For complete working examples, see:
- `composite_01_basic.py` - File system tree
- `composite_02_graphics.py` - Graphics shapes
- `composite_03_organization.py` - Company org chart
- `composite_05_exercise.py` - Menu system exercise
