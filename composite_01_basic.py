"""
Composite Pattern - Basic Example: File System Tree

The Composite pattern lets you compose objects into tree structures to represent
part-whole hierarchies. It allows clients to treat individual objects and
compositions of objects uniformly.

Key Components:
1. Component: Abstract interface for all objects in the composition
2. Leaf: Represents leaf objects (no children)
3. Composite: Defines behavior for components having children

This example demonstrates a file system with files (leaves) and folders (composites).
"""

from abc import ABC, abstractmethod
from typing import List


# Component - Abstract base class
class FileSystemComponent(ABC):
    """
    Abstract component that defines the interface for all objects
    in the composition (both files and folders).
    """

    def __init__(self, name: str):
        self.name = name

    @abstractmethod
    def get_size(self) -> int:
        """Calculate and return the size."""
        pass

    @abstractmethod
    def display(self, indent: int = 0) -> None:
        """Display the component structure."""
        pass

    @abstractmethod
    def search(self, name: str) -> List['FileSystemComponent']:
        """Search for components by name."""
        pass

    # Default implementations for composite operations
    # These will raise errors in leaf nodes
    def add(self, component: 'FileSystemComponent') -> None:
        raise NotImplementedError("Cannot add to a leaf node")

    def remove(self, component: 'FileSystemComponent') -> None:
        raise NotImplementedError("Cannot remove from a leaf node")

    def get_children(self) -> List['FileSystemComponent']:
        raise NotImplementedError("Leaf nodes have no children")


# Leaf - Represents individual files
class File(FileSystemComponent):
    """
    Leaf class representing a file.
    Files cannot have children and represent the end of the tree structure.
    """

    def __init__(self, name: str, size: int):
        super().__init__(name)
        self._size = size

    def get_size(self) -> int:
        """Return the file size."""
        return self._size

    def display(self, indent: int = 0) -> None:
        """Display the file with indentation."""
        print(f"{'  ' * indent}📄 {self.name} ({self._size} KB)")

    def search(self, name: str) -> List[FileSystemComponent]:
        """Search for the file by name."""
        if name.lower() in self.name.lower():
            return [self]
        return []


# Composite - Represents folders that can contain files and other folders
class Folder(FileSystemComponent):
    """
    Composite class representing a folder.
    Folders can contain both files (leaves) and other folders (composites).
    """

    def __init__(self, name: str):
        super().__init__(name)
        self._children: List[FileSystemComponent] = []

    def add(self, component: FileSystemComponent) -> None:
        """Add a file or folder to this folder."""
        self._children.append(component)

    def remove(self, component: FileSystemComponent) -> None:
        """Remove a file or folder from this folder."""
        self._children.remove(component)

    def get_children(self) -> List[FileSystemComponent]:
        """Return all children of this folder."""
        return self._children.copy()

    def get_size(self) -> int:
        """
        Calculate total size by recursively summing all children.
        This is the key benefit of the Composite pattern - uniform treatment.
        """
        total_size = 0
        for child in self._children:
            total_size += child.get_size()
        return total_size

    def display(self, indent: int = 0) -> None:
        """
        Display the folder structure recursively.
        This demonstrates tree traversal.
        """
        print(f"{'  ' * indent}📁 {self.name}/ ({self.get_size()} KB)")
        for child in self._children:
            child.display(indent + 1)

    def search(self, name: str) -> List[FileSystemComponent]:
        """
        Search recursively through all children.
        Returns a flat list of all matches.
        """
        results = []

        # Check if this folder matches
        if name.lower() in self.name.lower():
            results.append(self)

        # Search all children recursively
        for child in self._children:
            results.extend(child.search(name))

        return results


# Advanced Composite - Folder with additional features
class SmartFolder(Folder):
    """
    Extended folder with additional capabilities like filtering and statistics.
    """

    def count_files(self) -> int:
        """Count total number of files (leaves) recursively."""
        count = 0
        for child in self._children:
            if isinstance(child, File):
                count += 1
            elif isinstance(child, Folder):
                count += child.count_files()
        return count

    def count_folders(self) -> int:
        """Count total number of folders (composites) recursively."""
        count = 0
        for child in self._children:
            if isinstance(child, Folder):
                count += 1 + child.count_folders()
        return count

    def get_all_files(self) -> List[File]:
        """Get a flat list of all files in this folder tree."""
        files = []
        for child in self._children:
            if isinstance(child, File):
                files.append(child)
            elif isinstance(child, Folder):
                files.extend(child.get_all_files())
        return files

    def get_largest_file(self) -> File:
        """Find the largest file in this folder tree."""
        all_files = self.get_all_files()
        if not all_files:
            return None
        return max(all_files, key=lambda f: f.get_size())


def demonstrate_basic_operations():
    """Demonstrate basic file system operations."""
    print("=" * 70)
    print("BASIC FILE SYSTEM OPERATIONS")
    print("=" * 70)

    # Create individual files (leaves)
    readme = File("README.md", 5)
    main_py = File("main.py", 15)
    config = File("config.json", 3)

    # Create a simple folder (composite)
    root = Folder("project")
    root.add(readme)
    root.add(main_py)
    root.add(config)

    # Display the structure
    print("\n1. Simple folder structure:")
    root.display()

    # Demonstrate uniform treatment - get_size() works on both files and folders
    print(f"\n2. Total size: {root.get_size()} KB")
    print(f"   main.py size: {main_py.get_size()} KB")
    print("   (Notice: same method works for both File and Folder)")


def demonstrate_nested_structure():
    """Demonstrate nested folder structure (tree)."""
    print("\n" + "=" * 70)
    print("NESTED FOLDER STRUCTURE")
    print("=" * 70)

    # Create a complex nested structure
    root = Folder("MyProject")

    # Source folder
    src = Folder("src")
    src.add(File("main.py", 20))
    src.add(File("utils.py", 10))
    src.add(File("config.py", 5))

    # Utils subfolder
    utils = Folder("utils")
    utils.add(File("helpers.py", 8))
    utils.add(File("constants.py", 3))
    src.add(utils)

    # Tests folder
    tests = Folder("tests")
    tests.add(File("test_main.py", 12))
    tests.add(File("test_utils.py", 7))

    # Docs folder
    docs = Folder("docs")
    docs.add(File("README.md", 6))
    docs.add(File("API.md", 15))

    # Build the tree
    root.add(src)
    root.add(tests)
    root.add(docs)
    root.add(File("setup.py", 4))
    root.add(File(".gitignore", 1))

    # Display the complete tree
    print("\n1. Complete project structure:")
    root.display()

    # Calculate sizes at different levels
    print(f"\n2. Size calculations:")
    print(f"   Total project size: {root.get_size()} KB")
    print(f"   Source code size: {src.get_size()} KB")
    print(f"   Tests size: {tests.get_size()} KB")
    print(f"   Docs size: {docs.get_size()} KB")


def demonstrate_search():
    """Demonstrate recursive search operations."""
    print("\n" + "=" * 70)
    print("SEARCH OPERATIONS")
    print("=" * 70)

    # Build a structure to search
    root = Folder("workspace")

    project1 = Folder("project_alpha")
    project1.add(File("main.py", 20))
    project1.add(File("test_main.py", 10))

    project2 = Folder("project_beta")
    project2.add(File("app.py", 15))
    project2.add(File("test_app.py", 8))

    root.add(project1)
    root.add(project2)
    root.add(File("global_config.py", 5))

    print("\n1. Workspace structure:")
    root.display()

    # Search for items
    print("\n2. Search for 'test':")
    results = root.search("test")
    for item in results:
        print(f"   Found: {item.name}")

    print("\n3. Search for 'project':")
    results = root.search("project")
    for item in results:
        print(f"   Found: {item.name}")


def demonstrate_smart_folder():
    """Demonstrate SmartFolder with advanced features."""
    print("\n" + "=" * 70)
    print("SMART FOLDER - ADVANCED FEATURES")
    print("=" * 70)

    # Create a smart folder hierarchy
    root = SmartFolder("Development")

    python_folder = SmartFolder("Python")
    python_folder.add(File("script1.py", 25))
    python_folder.add(File("script2.py", 40))
    python_folder.add(File("script3.py", 15))

    javascript_folder = SmartFolder("JavaScript")
    javascript_folder.add(File("app.js", 50))
    javascript_folder.add(File("utils.js", 20))

    root.add(python_folder)
    root.add(javascript_folder)
    root.add(File("README.md", 10))

    print("\n1. Development structure:")
    root.display()

    # Advanced statistics
    print(f"\n2. Statistics:")
    print(f"   Total files: {root.count_files()}")
    print(f"   Total folders: {root.count_folders()}")
    print(f"   Total size: {root.get_size()} KB")

    # Get all files
    print(f"\n3. All files in the tree:")
    all_files = root.get_all_files()
    for file in all_files:
        print(f"   - {file.name} ({file.get_size()} KB)")

    # Find largest file
    largest = root.get_largest_file()
    print(f"\n4. Largest file: {largest.name} ({largest.get_size()} KB)")


def demonstrate_dynamic_modification():
    """Demonstrate adding and removing components dynamically."""
    print("\n" + "=" * 70)
    print("DYNAMIC MODIFICATION")
    print("=" * 70)

    root = Folder("project")
    src = Folder("src")
    root.add(src)

    print("1. Initial structure:")
    root.display()
    print(f"   Size: {root.get_size()} KB")

    # Add files
    file1 = File("main.py", 30)
    file2 = File("utils.py", 20)
    src.add(file1)
    src.add(file2)

    print("\n2. After adding files:")
    root.display()
    print(f"   Size: {root.get_size()} KB")

    # Remove a file
    src.remove(file2)

    print("\n3. After removing utils.py:")
    root.display()
    print(f"   Size: {root.get_size()} KB")

    # Add a new folder
    tests = Folder("tests")
    tests.add(File("test_main.py", 15))
    root.add(tests)

    print("\n4. After adding tests folder:")
    root.display()
    print(f"   Size: {root.get_size()} KB")


def main():
    """Main demonstration function."""
    print("\n" + "=" * 70)
    print("COMPOSITE PATTERN - FILE SYSTEM EXAMPLE")
    print("=" * 70)
    print("\nThe Composite pattern allows us to build tree structures where")
    print("individual objects (Files) and compositions (Folders) can be")
    print("treated uniformly through a common interface.")

    demonstrate_basic_operations()
    demonstrate_nested_structure()
    demonstrate_search()
    demonstrate_smart_folder()
    demonstrate_dynamic_modification()

    print("\n" + "=" * 70)
    print("KEY BENEFITS:")
    print("=" * 70)
    print("1. Uniform Treatment: Same interface for files and folders")
    print("2. Recursive Operations: Operations cascade through the tree")
    print("3. Easy Extension: Add new component types easily")
    print("4. Natural Tree Structure: Models hierarchical data intuitively")
    print("5. Simplified Client Code: No need to distinguish between leaf/composite")


if __name__ == "__main__":
    main()
