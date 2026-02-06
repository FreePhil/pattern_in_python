"""
Flyweight Pattern - Forest Simulation

Demonstrates the Flyweight pattern in a game/simulation context where we need
to render thousands of trees. Instead of storing tree type data (mesh, texture,
color) for each tree, we share this data among trees of the same type.

This example shows:
- Significant memory savings with large numbers of objects
- Clear separation between intrinsic (shared) and extrinsic (unique) state
- Real-world game development scenario
"""

import sys
import random
from typing import Dict, List, Tuple


class TreeType:
    """
    Flyweight: Represents shared state for trees of the same type.

    Intrinsic state (shared):
    - name: Type of tree (Oak, Pine, etc.)
    - color: Color of the tree
    - texture: Texture data (simulated as large string)
    - mesh: 3D mesh data (simulated as large string)
    """

    def __init__(self, name: str, color: str):
        self.name = name
        self.color = color

        # Simulate heavy resources (textures, 3D models, etc.)
        # In a real game, these would be actual texture/mesh data
        self.texture = f"[Texture data for {name} tree: {color}]" * 500
        self.mesh = f"[3D mesh data for {name} tree]" * 500

        print(f"  + Creating TreeType: {name} ({color})")

    def render(self, x: float, y: float, scale: float) -> str:
        """
        Render a tree of this type at the specified location.

        Args:
            x, y: Position (extrinsic state)
            scale: Size multiplier (extrinsic state)
        """
        return f"{self.name} tree ({self.color}) at ({x:.1f}, {y:.1f}), scale={scale:.1f}"

    def __sizeof__(self):
        """Calculate approximate memory size."""
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.name)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self.texture)
        size += sys.getsizeof(self.mesh)
        return size


class TreeFactory:
    """
    Flyweight Factory: Manages and reuses TreeType instances.

    Ensures that we only create one TreeType instance for each unique
    combination of tree properties.
    """

    def __init__(self):
        self._tree_types: Dict[Tuple[str, str], TreeType] = {}

    def get_tree_type(self, name: str, color: str) -> TreeType:
        """
        Get or create a tree type.

        Returns an existing TreeType if one matches, otherwise creates a new one.
        """
        key = (name, color)

        if key not in self._tree_types:
            self._tree_types[key] = TreeType(name, color)
        else:
            print(f"  ~ Reusing TreeType: {name} ({color})")

        return self._tree_types[key]

    def get_tree_type_count(self) -> int:
        """Return the number of unique tree types."""
        return len(self._tree_types)

    def get_total_memory(self) -> int:
        """Calculate total memory used by all tree types."""
        return sum(tree_type.__sizeof__() for tree_type in self._tree_types.values())


class Tree:
    """
    Context: Represents a single tree in the forest.

    Extrinsic state (unique to each tree):
    - x, y: Position in the world
    - scale: Size of the tree

    The TreeType (intrinsic state) is shared among many trees.
    """

    def __init__(self, x: float, y: float, scale: float, tree_type: TreeType):
        self.x = x
        self.y = y
        self.scale = scale
        self.tree_type = tree_type  # Reference to shared Flyweight

    def render(self) -> str:
        """Render this tree."""
        return self.tree_type.render(self.x, self.y, self.scale)

    def __sizeof__(self):
        """Calculate approximate memory size (just the unique state)."""
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.x)
        size += sys.getsizeof(self.y)
        size += sys.getsizeof(self.scale)
        size += sys.getsizeof(self.tree_type)  # Just the reference
        return size


class Forest:
    """
    Client: Manages a collection of trees using the Flyweight pattern.
    """

    def __init__(self):
        self.trees: List[Tree] = []
        self.tree_factory = TreeFactory()

    def plant_tree(self, x: float, y: float, scale: float, name: str, color: str):
        """Plant a tree in the forest."""
        tree_type = self.tree_factory.get_tree_type(name, color)
        tree = Tree(x, y, scale, tree_type)
        self.trees.append(tree)

    def render_forest(self, max_display: int = 10):
        """Render the forest (show sample of trees)."""
        print(f"\n=== Rendering Forest ({len(self.trees)} trees) ===")
        for tree in self.trees[:max_display]:
            print(f"  {tree.render()}")
        if len(self.trees) > max_display:
            print(f"  ... and {len(self.trees) - max_display} more trees")

    def get_memory_stats(self):
        """Calculate and display memory usage statistics."""
        tree_memory = sum(tree.__sizeof__() for tree in self.trees)
        type_memory = self.tree_factory.get_total_memory()
        total_memory = tree_memory + type_memory

        print(f"\n=== Memory Statistics (WITH Flyweight) ===")
        print(f"Total trees: {len(self.trees)}")
        print(f"Unique tree types: {self.tree_factory.get_tree_type_count()}")
        print(f"Tree objects memory: {tree_memory:,} bytes ({tree_memory / 1024:.2f} KB)")
        print(f"TreeType objects memory: {type_memory:,} bytes ({type_memory / 1024:.2f} KB)")
        print(f"Total memory: {total_memory:,} bytes ({total_memory / 1024:.2f} KB)")
        print(f"Average memory per tree: {total_memory / len(self.trees):.2f} bytes")

        return total_memory


# ============================================================================
# WITHOUT FLYWEIGHT (For Comparison)
# ============================================================================

class TreeWithoutFlyweight:
    """Tree that stores all properties (no sharing)."""

    def __init__(self, x: float, y: float, scale: float, name: str, color: str):
        self.x = x
        self.y = y
        self.scale = scale
        self.name = name
        self.color = color

        # Each tree stores its own texture and mesh data (wasteful!)
        self.texture = f"[Texture data for {name} tree: {color}]" * 500
        self.mesh = f"[3D mesh data for {name} tree]" * 500

    def render(self) -> str:
        return f"{self.name} tree ({self.color}) at ({self.x:.1f}, {self.y:.1f}), scale={self.scale:.1f}"

    def __sizeof__(self):
        size = object.__sizeof__(self)
        size += sys.getsizeof(self.x)
        size += sys.getsizeof(self.y)
        size += sys.getsizeof(self.scale)
        size += sys.getsizeof(self.name)
        size += sys.getsizeof(self.color)
        size += sys.getsizeof(self.texture)
        size += sys.getsizeof(self.mesh)
        return size


class ForestWithoutFlyweight:
    """Forest that doesn't use the Flyweight pattern."""

    def __init__(self):
        self.trees: List[TreeWithoutFlyweight] = []

    def plant_tree(self, x: float, y: float, scale: float, name: str, color: str):
        tree = TreeWithoutFlyweight(x, y, scale, name, color)
        self.trees.append(tree)

    def get_memory_stats(self):
        """Calculate and display memory usage statistics."""
        total_memory = sum(tree.__sizeof__() for tree in self.trees)

        print(f"\n=== Memory Statistics (WITHOUT Flyweight) ===")
        print(f"Total trees: {len(self.trees)}")
        print(f"Total memory: {total_memory:,} bytes ({total_memory / 1024:.2f} KB)")
        print(f"Average memory per tree: {total_memory / len(self.trees):.2f} bytes")

        return total_memory


# ============================================================================
# DEMONSTRATION
# ============================================================================

def demonstrate_forest():
    """Demonstrate the Flyweight pattern with forest simulation."""

    print("=" * 70)
    print("FLYWEIGHT PATTERN - FOREST SIMULATION")
    print("=" * 70)

    # Define tree types we'll use
    tree_types = [
        ("Oak", "green"),
        ("Oak", "dark-green"),
        ("Pine", "green"),
        ("Pine", "blue-green"),
        ("Birch", "light-green"),
        ("Maple", "orange"),
        ("Maple", "red"),
    ]

    # Number of trees to plant
    num_trees = 1000

    print(f"\nPlanting {num_trees} trees in the forest...")

    # Create forest WITH Flyweight pattern
    print("\n" + "=" * 70)
    print("CREATING FOREST WITH FLYWEIGHT PATTERN")
    print("=" * 70)

    forest = Forest()

    # Plant trees randomly
    random.seed(42)  # For reproducible results
    for i in range(num_trees):
        x = random.uniform(0, 1000)
        y = random.uniform(0, 1000)
        scale = random.uniform(0.5, 2.0)
        name, color = random.choice(tree_types)

        forest.plant_tree(x, y, scale, name, color)

        # Show progress for first few trees
        if i < 10:
            pass  # Factory already prints messages

    forest.render_forest(max_display=5)
    memory_with = forest.get_memory_stats()

    # Create forest WITHOUT Flyweight pattern
    print("\n" + "=" * 70)
    print("CREATING FOREST WITHOUT FLYWEIGHT PATTERN (For Comparison)")
    print("=" * 70)

    forest_no_flyweight = ForestWithoutFlyweight()

    # Plant the same trees
    random.seed(42)  # Same random sequence
    for _ in range(num_trees):
        x = random.uniform(0, 1000)
        y = random.uniform(0, 1000)
        scale = random.uniform(0.5, 2.0)
        name, color = random.choice(tree_types)

        forest_no_flyweight.plant_tree(x, y, scale, name, color)

    memory_without = forest_no_flyweight.get_memory_stats()

    # Calculate savings
    print("\n" + "=" * 70)
    print("MEMORY SAVINGS ANALYSIS")
    print("=" * 70)

    savings = memory_without - memory_with
    savings_percent = (savings / memory_without) * 100

    print(f"Memory with Flyweight: {memory_with:,} bytes ({memory_with / 1024:.2f} KB)")
    print(f"Memory without Flyweight: {memory_without:,} bytes ({memory_without / 1024:.2f} KB)")
    print(f"Memory saved: {savings:,} bytes ({savings / 1024:.2f} KB)")
    print(f"Percentage saved: {savings_percent:.1f}%")
    print(f"Space efficiency: {memory_without / memory_with:.2f}x more efficient")

    # Scale analysis
    print("\n" + "=" * 70)
    print("SCALING ANALYSIS")
    print("=" * 70)

    tree_obj_size = forest.trees[0].__sizeof__() if forest.trees else 0
    tree_no_fly_size = forest_no_flyweight.trees[0].__sizeof__() if forest_no_flyweight.trees else 0

    print(f"Size per tree with Flyweight: {tree_obj_size} bytes")
    print(f"Size per tree without Flyweight: {tree_no_fly_size} bytes")
    print(f"Size reduction per tree: {tree_no_fly_size - tree_obj_size} bytes")
    print(f"\nWith 10,000 trees:")
    print(f"  - WITH Flyweight: ~{(tree_obj_size * 10000 + memory_with / num_trees * forest.tree_factory.get_tree_type_count()) / 1024 / 1024:.2f} MB")
    print(f"  - WITHOUT Flyweight: ~{tree_no_fly_size * 10000 / 1024 / 1024:.2f} MB")
    print(f"\nWith 100,000 trees:")
    print(f"  - WITH Flyweight: ~{(tree_obj_size * 100000 + memory_with / num_trees * forest.tree_factory.get_tree_type_count()) / 1024 / 1024:.2f} MB")
    print(f"  - WITHOUT Flyweight: ~{tree_no_fly_size * 100000 / 1024 / 1024:.2f} MB")

    print("\n" + "=" * 70)
    print("KEY INSIGHTS")
    print("=" * 70)
    print("1. Shared state (TreeType) includes heavy resources: textures, meshes")
    print("2. Unique state (Tree) only stores position and scale")
    print(f"3. {num_trees} trees share only {forest.tree_factory.get_tree_type_count()} TreeType objects")
    print("4. Memory savings are dramatic with large numbers of objects")
    print("5. Perfect for games with thousands of similar objects")
    print("6. The more objects share state, the greater the savings")


if __name__ == "__main__":
    demonstrate_forest()
