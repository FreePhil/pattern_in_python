"""
Composite Pattern - Graphics Example: Shapes and Groups

This example demonstrates the Composite pattern in a graphics system where
individual shapes (circles, rectangles) and groups of shapes can be treated
uniformly. This is commonly used in drawing applications like Adobe Illustrator
or vector graphics libraries.

Key Concepts:
- Shapes are leaves (cannot contain other shapes)
- Groups are composites (can contain shapes and other groups)
- All support common operations: draw, move, resize, get bounds
"""

from abc import ABC, abstractmethod
from typing import List, Tuple
from dataclasses import dataclass


@dataclass
class Point:
    """Represents a 2D point."""
    x: float
    y: float

    def __add__(self, other: 'Point') -> 'Point':
        return Point(self.x + other.x, self.y + other.y)

    def __str__(self) -> str:
        return f"({self.x}, {self.y})"


@dataclass
class Bounds:
    """Represents bounding box of a graphic object."""
    min_x: float
    min_y: float
    max_x: float
    max_y: float

    @property
    def width(self) -> float:
        return self.max_x - self.min_x

    @property
    def height(self) -> float:
        return self.max_y - self.min_y

    def __str__(self) -> str:
        return f"[{self.min_x}, {self.min_y}] to [{self.max_x}, {self.max_y}]"


# Component - Abstract base for all graphic objects
class Graphic(ABC):
    """
    Abstract component for all graphic objects.
    Both individual shapes and groups implement this interface.
    """

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def draw(self, indent: int = 0) -> None:
        """Draw the graphic object."""
        pass

    @abstractmethod
    def move(self, dx: float, dy: float) -> None:
        """Move the graphic object by the given delta."""
        pass

    @abstractmethod
    def get_bounds(self) -> Bounds:
        """Get the bounding box of the graphic object."""
        pass

    @abstractmethod
    def scale(self, factor: float) -> None:
        """Scale the graphic object by the given factor."""
        pass

    @abstractmethod
    def get_area(self) -> float:
        """Calculate the total area."""
        pass

    # Default implementations for composite operations
    def add(self, graphic: 'Graphic') -> None:
        raise NotImplementedError("Cannot add to a leaf graphic")

    def remove(self, graphic: 'Graphic') -> None:
        raise NotImplementedError("Cannot remove from a leaf graphic")

    def get_children(self) -> List['Graphic']:
        raise NotImplementedError("Leaf graphics have no children")


# Leaf - Circle shape
class Circle(Graphic):
    """
    Leaf class representing a circle.
    Cannot contain other graphics.
    """

    def __init__(self, name: str, center: Point, radius: float):
        super().__init__(name)
        self.center = center
        self.radius = radius

    def draw(self, indent: int = 0) -> None:
        """Draw the circle."""
        prefix = "  " * indent
        print(f"{prefix}⭕ Circle '{self.name}' at {self.center}, radius={self.radius:.1f}")

    def move(self, dx: float, dy: float) -> None:
        """Move the circle."""
        self.center.x += dx
        self.center.y += dy

    def get_bounds(self) -> Bounds:
        """Get bounding box of the circle."""
        return Bounds(
            self.center.x - self.radius,
            self.center.y - self.radius,
            self.center.x + self.radius,
            self.center.y + self.radius
        )

    def scale(self, factor: float) -> None:
        """Scale the circle."""
        self.radius *= factor

    def get_area(self) -> float:
        """Calculate circle area."""
        import math
        return math.pi * self.radius ** 2


# Leaf - Rectangle shape
class Rectangle(Graphic):
    """
    Leaf class representing a rectangle.
    Cannot contain other graphics.
    """

    def __init__(self, name: str, top_left: Point, width: float, height: float):
        super().__init__(name)
        self.top_left = top_left
        self.width = width
        self.height = height

    def draw(self, indent: int = 0) -> None:
        """Draw the rectangle."""
        prefix = "  " * indent
        print(f"{prefix}▭ Rectangle '{self.name}' at {self.top_left}, "
              f"{self.width:.1f}x{self.height:.1f}")

    def move(self, dx: float, dy: float) -> None:
        """Move the rectangle."""
        self.top_left.x += dx
        self.top_left.y += dy

    def get_bounds(self) -> Bounds:
        """Get bounding box of the rectangle."""
        return Bounds(
            self.top_left.x,
            self.top_left.y,
            self.top_left.x + self.width,
            self.top_left.y + self.height
        )

    def scale(self, factor: float) -> None:
        """Scale the rectangle."""
        self.width *= factor
        self.height *= factor

    def get_area(self) -> float:
        """Calculate rectangle area."""
        return self.width * self.height


# Leaf - Line shape
class Line(Graphic):
    """
    Leaf class representing a line.
    Cannot contain other graphics.
    """

    def __init__(self, name: str, start: Point, end: Point):
        super().__init__(name)
        self.start = start
        self.end = end

    def draw(self, indent: int = 0) -> None:
        """Draw the line."""
        prefix = "  " * indent
        print(f"{prefix}━ Line '{self.name}' from {self.start} to {self.end}")

    def move(self, dx: float, dy: float) -> None:
        """Move the line."""
        self.start.x += dx
        self.start.y += dy
        self.end.x += dx
        self.end.y += dy

    def get_bounds(self) -> Bounds:
        """Get bounding box of the line."""
        return Bounds(
            min(self.start.x, self.end.x),
            min(self.start.y, self.end.y),
            max(self.start.x, self.end.x),
            max(self.start.y, self.end.y)
        )

    def scale(self, factor: float) -> None:
        """Scale the line from its center."""
        # Calculate center
        center_x = (self.start.x + self.end.x) / 2
        center_y = (self.start.y + self.end.y) / 2

        # Scale relative to center
        self.start.x = center_x + (self.start.x - center_x) * factor
        self.start.y = center_y + (self.start.y - center_y) * factor
        self.end.x = center_x + (self.end.x - center_x) * factor
        self.end.y = center_y + (self.end.y - center_y) * factor

    def get_area(self) -> float:
        """Lines have no area."""
        return 0.0


# Composite - Group of graphics
class GraphicGroup(Graphic):
    """
    Composite class representing a group of graphics.
    Can contain both individual shapes and other groups.
    """

    def __init__(self, name: str):
        super().__init__(name)
        self._children: List[Graphic] = []

    def add(self, graphic: Graphic) -> None:
        """Add a graphic to this group."""
        self._children.append(graphic)

    def remove(self, graphic: Graphic) -> None:
        """Remove a graphic from this group."""
        self._children.remove(graphic)

    def get_children(self) -> List[Graphic]:
        """Get all children in this group."""
        return self._children.copy()

    def draw(self, indent: int = 0) -> None:
        """
        Draw the group and all its children recursively.
        This demonstrates recursive tree traversal.
        """
        prefix = "  " * indent
        print(f"{prefix}📁 Group '{self.name}' ({len(self._children)} items)")
        for child in self._children:
            child.draw(indent + 1)

    def move(self, dx: float, dy: float) -> None:
        """
        Move all children by the same delta.
        This shows uniform treatment - same operation works on all children.
        """
        for child in self._children:
            child.move(dx, dy)

    def get_bounds(self) -> Bounds:
        """
        Calculate bounding box that contains all children.
        This is a recursive aggregation operation.
        """
        if not self._children:
            return Bounds(0, 0, 0, 0)

        # Get bounds of first child
        first_bounds = self._children[0].get_bounds()
        min_x, min_y = first_bounds.min_x, first_bounds.min_y
        max_x, max_y = first_bounds.max_x, first_bounds.max_y

        # Expand to include all children
        for child in self._children[1:]:
            bounds = child.get_bounds()
            min_x = min(min_x, bounds.min_x)
            min_y = min(min_y, bounds.min_y)
            max_x = max(max_x, bounds.max_x)
            max_y = max(max_y, bounds.max_y)

        return Bounds(min_x, min_y, max_x, max_y)

    def scale(self, factor: float) -> None:
        """
        Scale all children by the same factor.
        Demonstrates operation cascading through the tree.
        """
        for child in self._children:
            child.scale(factor)

    def get_area(self) -> float:
        """
        Calculate total area of all children.
        Recursive aggregation operation.
        """
        return sum(child.get_area() for child in self._children)

    def count_shapes(self) -> int:
        """Count total number of shapes (including nested)."""
        count = 0
        for child in self._children:
            if isinstance(child, GraphicGroup):
                count += child.count_shapes()
            else:
                count += 1
        return count


def demonstrate_basic_graphics():
    """Demonstrate basic shape operations."""
    print("=" * 70)
    print("BASIC GRAPHICS OPERATIONS")
    print("=" * 70)

    # Create individual shapes
    circle = Circle("Circle1", Point(10, 10), 5)
    rectangle = Rectangle("Rect1", Point(20, 20), 10, 15)
    line = Line("Line1", Point(0, 0), Point(10, 10))

    print("\n1. Individual shapes:")
    circle.draw()
    rectangle.draw()
    line.draw()

    # Demonstrate uniform interface
    print("\n2. Bounds (uniform operation on all shapes):")
    print(f"   Circle bounds: {circle.get_bounds()}")
    print(f"   Rectangle bounds: {rectangle.get_bounds()}")
    print(f"   Line bounds: {line.get_bounds()}")

    # Demonstrate area calculation
    print("\n3. Areas:")
    print(f"   Circle area: {circle.get_area():.2f}")
    print(f"   Rectangle area: {rectangle.get_area():.2f}")
    print(f"   Line area: {line.get_area():.2f}")


def demonstrate_simple_group():
    """Demonstrate grouping of shapes."""
    print("\n" + "=" * 70)
    print("SIMPLE GROUPING")
    print("=" * 70)

    # Create shapes
    circle = Circle("C1", Point(5, 5), 3)
    rectangle = Rectangle("R1", Point(10, 10), 8, 6)

    # Create a group
    group = GraphicGroup("MyGroup")
    group.add(circle)
    group.add(rectangle)

    print("\n1. Group structure:")
    group.draw()

    # Perform operations on the group
    print(f"\n2. Group bounds: {group.get_bounds()}")
    print(f"   Group total area: {group.get_area():.2f}")

    # Move the entire group
    print("\n3. Moving group by (5, 5)...")
    group.move(5, 5)
    group.draw()
    print(f"   New group bounds: {group.get_bounds()}")


def demonstrate_nested_groups():
    """Demonstrate nested groups (tree structure)."""
    print("\n" + "=" * 70)
    print("NESTED GROUPS - COMPLEX HIERARCHY")
    print("=" * 70)

    # Create a face using nested groups

    # Left eye group
    left_eye = GraphicGroup("LeftEye")
    left_eye.add(Circle("Pupil", Point(20, 20), 2))
    left_eye.add(Circle("Iris", Point(20, 20), 5))

    # Right eye group
    right_eye = GraphicGroup("RightEye")
    right_eye.add(Circle("Pupil", Point(40, 20), 2))
    right_eye.add(Circle("Iris", Point(40, 20), 5))

    # Eyes group (contains both eye groups)
    eyes = GraphicGroup("Eyes")
    eyes.add(left_eye)
    eyes.add(right_eye)

    # Mouth group
    mouth = GraphicGroup("Mouth")
    mouth.add(Line("Line1", Point(20, 40), Point(30, 45)))
    mouth.add(Line("Line2", Point(30, 45), Point(40, 40)))

    # Face group (contains everything)
    face = GraphicGroup("Face")
    face.add(Circle("Head", Point(30, 30), 25))
    face.add(eyes)
    face.add(mouth)

    print("\n1. Complete face structure:")
    face.draw()

    print(f"\n2. Face statistics:")
    print(f"   Total bounds: {face.get_bounds()}")
    print(f"   Total area: {face.get_area():.2f}")
    print(f"   Total shapes: {face.count_shapes()}")

    # Operations cascade through the entire tree
    print("\n3. Scaling entire face by 0.8...")
    face.scale(0.8)
    face.draw()

    print("\n4. Moving entire face by (50, 50)...")
    face.move(50, 50)
    print(f"   New bounds: {face.get_bounds()}")


def demonstrate_scene_composition():
    """Demonstrate building a complex scene."""
    print("\n" + "=" * 70)
    print("SCENE COMPOSITION")
    print("=" * 70)

    # Create a house
    house = GraphicGroup("House")
    house.add(Rectangle("Base", Point(0, 20), 30, 20))

    # Roof (as a group of lines)
    roof = GraphicGroup("Roof")
    roof.add(Line("Left", Point(0, 20), Point(15, 10)))
    roof.add(Line("Right", Point(15, 10), Point(30, 20)))
    house.add(roof)

    house.add(Rectangle("Door", Point(10, 25), 8, 15))
    house.add(Rectangle("Window", Point(5, 25), 4, 4))

    # Create a tree
    tree = GraphicGroup("Tree")
    tree.add(Rectangle("Trunk", Point(40, 30), 3, 10))
    tree.add(Circle("Leaves", Point(41.5, 25), 6))

    # Create the complete scene
    scene = GraphicGroup("Scene")
    scene.add(house)
    scene.add(tree)
    scene.add(Rectangle("Ground", Point(0, 40), 80, 5))
    scene.add(Circle("Sun", Point(70, 5), 5))

    print("\n1. Complete scene:")
    scene.draw()

    print(f"\n2. Scene statistics:")
    print(f"   Scene bounds: {scene.get_bounds()}")
    print(f"   Total shapes: {scene.count_shapes()}")
    print(f"   Total area: {scene.get_area():.2f}")


def demonstrate_dynamic_composition():
    """Demonstrate adding and removing from groups dynamically."""
    print("\n" + "=" * 70)
    print("DYNAMIC COMPOSITION")
    print("=" * 70)

    canvas = GraphicGroup("Canvas")

    print("1. Empty canvas:")
    canvas.draw()
    print(f"   Shapes: {canvas.count_shapes()}")

    # Add shapes one by one
    shape1 = Circle("Circle1", Point(10, 10), 5)
    canvas.add(shape1)

    print("\n2. After adding a circle:")
    canvas.draw()
    print(f"   Shapes: {canvas.count_shapes()}")

    # Add a group
    group = GraphicGroup("MyGroup")
    group.add(Rectangle("Rect1", Point(20, 20), 10, 8))
    group.add(Rectangle("Rect2", Point(25, 25), 5, 5))
    canvas.add(group)

    print("\n3. After adding a group with 2 rectangles:")
    canvas.draw()
    print(f"   Shapes: {canvas.count_shapes()}")

    # Remove the circle
    canvas.remove(shape1)

    print("\n4. After removing the circle:")
    canvas.draw()
    print(f"   Shapes: {canvas.count_shapes()}")


def demonstrate_uniform_treatment():
    """
    Demonstrate the power of uniform treatment - same code works for
    both individual shapes and groups.
    """
    print("\n" + "=" * 70)
    print("UNIFORM TREATMENT - KEY BENEFIT")
    print("=" * 70)

    # Create different types of graphics
    graphics: List[Graphic] = []

    # A single circle
    graphics.append(Circle("SingleCircle", Point(10, 10), 5))

    # A single rectangle
    graphics.append(Rectangle("SingleRect", Point(20, 20), 10, 8))

    # A simple group
    simple_group = GraphicGroup("SimpleGroup")
    simple_group.add(Circle("C1", Point(30, 30), 3))
    simple_group.add(Circle("C2", Point(35, 30), 3))
    graphics.append(simple_group)

    # A complex nested group
    complex_group = GraphicGroup("ComplexGroup")
    subgroup = GraphicGroup("Subgroup")
    subgroup.add(Rectangle("R1", Point(40, 40), 5, 5))
    subgroup.add(Rectangle("R2", Point(45, 45), 5, 5))
    complex_group.add(subgroup)
    complex_group.add(Line("L1", Point(40, 40), Point(50, 50)))
    graphics.append(complex_group)

    print("\n1. All graphics (uniform interface):")
    for graphic in graphics:
        graphic.draw()
        print(f"   -> Bounds: {graphic.get_bounds()}")
        print(f"   -> Area: {graphic.get_area():.2f}\n")

    print("2. Moving all graphics by (10, 10)...")
    print("   (Same operation works on leaves and composites)")
    for graphic in graphics:
        graphic.move(10, 10)

    print("\n3. After moving:")
    for graphic in graphics:
        print(f"   {graphic.name}: {graphic.get_bounds()}")


def main():
    """Main demonstration function."""
    print("\n" + "=" * 70)
    print("COMPOSITE PATTERN - GRAPHICS SYSTEM")
    print("=" * 70)
    print("\nThis example shows how the Composite pattern enables building")
    print("complex graphics from simple shapes, where individual shapes and")
    print("groups of shapes share the same interface.")

    demonstrate_basic_graphics()
    demonstrate_simple_group()
    demonstrate_nested_groups()
    demonstrate_scene_composition()
    demonstrate_dynamic_composition()
    demonstrate_uniform_treatment()

    print("\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("1. Leaf objects (Circle, Rectangle, Line) represent atomic elements")
    print("2. Composite objects (GraphicGroup) can contain leaves and other composites")
    print("3. All objects share the same interface (draw, move, scale, etc.)")
    print("4. Operations cascade recursively through the tree structure")
    print("5. Client code doesn't need to distinguish between leaf and composite")
    print("\nCommon Use Cases:")
    print("- Vector graphics editors (Adobe Illustrator, Inkscape)")
    print("- GUI frameworks (nested panels and widgets)")
    print("- Scene graphs in game engines")
    print("- Document object models (DOM in browsers)")


if __name__ == "__main__":
    main()
