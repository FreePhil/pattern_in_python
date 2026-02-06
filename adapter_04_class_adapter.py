"""
ADAPTER PATTERN - Class Adapter vs Object Adapter

There are TWO ways to implement the Adapter Pattern:

1. OBJECT ADAPTER (Composition) - Uses an instance of the adaptee
2. CLASS ADAPTER (Inheritance) - Inherits from the adaptee

Python supports both. This example demonstrates the difference.
"""

# Adaptee - The class we want to adapt
class LegacyRectangle:
    """Old rectangle class with different method names"""
    def __init__(self, x1, y1, x2, y2):
        self.x1 = x1
        self.y1 = y1
        self.x2 = x2
        self.y2 = y2

    def get_width(self):
        return self.x2 - self.x1

    def get_height(self):
        return self.y2 - self.y1


# Target Interface - What modern code expects
class Shape:
    """Modern shape interface"""
    def area(self):
        raise NotImplementedError()

    def perimeter(self):
        raise NotImplementedError()


# ============================================================
# APPROACH 1: OBJECT ADAPTER (Composition - Recommended)
# ============================================================

class RectangleObjectAdapter(Shape):
    """
    Object Adapter - Uses composition (HAS-A relationship)

    Advantages:
    - More flexible (can adapt multiple classes)
    - Follows composition over inheritance principle
    - Can adapt at runtime
    """
    def __init__(self, legacy_rectangle):
        self.rectangle = legacy_rectangle  # Composition

    def area(self):
        return self.rectangle.get_width() * self.rectangle.get_height()

    def perimeter(self):
        return 2 * (self.rectangle.get_width() + self.rectangle.get_height())


# ============================================================
# APPROACH 2: CLASS ADAPTER (Inheritance)
# ============================================================

class RectangleClassAdapter(LegacyRectangle, Shape):
    """
    Class Adapter - Uses inheritance (IS-A relationship)

    Advantages:
    - Simpler (no need to delegate calls)
    - Can override adaptee's methods

    Disadvantages:
    - Less flexible
    - Can only adapt one class
    - Tight coupling
    """
    def __init__(self, x1, y1, x2, y2):
        super().__init__(x1, y1, x2, y2)

    def area(self):
        return self.get_width() * self.get_height()

    def perimeter(self):
        return 2 * (self.get_width() + self.get_height())


# Client code
def print_shape_info(shape, name):
    """Client code that works with Shape interface"""
    print(f"\n{name}:")
    print(f"  Area: {shape.area()}")
    print(f"  Perimeter: {shape.perimeter()}")


if __name__ == "__main__":
    print("=== Class Adapter vs Object Adapter ===\n")

    # Create a legacy rectangle
    legacy_rect = LegacyRectangle(0, 0, 10, 5)
    print(f"Legacy Rectangle: width={legacy_rect.get_width()}, height={legacy_rect.get_height()}")

    print("\n" + "="*60)

    # Using Object Adapter (Composition)
    print("\n1. OBJECT ADAPTER (Composition):")
    object_adapter = RectangleObjectAdapter(legacy_rect)
    print_shape_info(object_adapter, "Rectangle (Object Adapter)")

    # Using Class Adapter (Inheritance)
    print("\n2. CLASS ADAPTER (Inheritance):")
    class_adapter = RectangleClassAdapter(0, 0, 10, 5)
    print_shape_info(class_adapter, "Rectangle (Class Adapter)")

    print("\n" + "="*60)
    print("\n📚 WHEN TO USE WHICH:\n")
    print("Object Adapter (Composition):")
    print("  ✓ Use when you need flexibility")
    print("  ✓ Use when adapting multiple classes")
    print("  ✓ Use when you want loose coupling")
    print("  ✓ RECOMMENDED in most cases")

    print("\nClass Adapter (Inheritance):")
    print("  ✓ Use when you need to override adaptee methods")
    print("  ✓ Use when adapting a single, stable class")
    print("  ✓ Use when you need access to protected members")

    print("\n" + "="*60)

    # Demonstrating flexibility of Object Adapter
    print("\n3. FLEXIBILITY EXAMPLE:")
    print("\nObject Adapter can adapt different instances:")

    rect1 = LegacyRectangle(0, 0, 5, 5)
    rect2 = LegacyRectangle(0, 0, 20, 10)

    adapter1 = RectangleObjectAdapter(rect1)
    adapter2 = RectangleObjectAdapter(rect2)

    print_shape_info(adapter1, "Small Rectangle")
    print_shape_info(adapter2, "Large Rectangle")
