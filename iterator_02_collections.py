"""
ITERATOR PATTERN - Different Collection Types

Scenario: You have different types of collections (Array, LinkedList, Tree)
but want to iterate through them all the same way.

The Iterator Pattern allows uniform traversal regardless of the
underlying data structure.
"""

# ============================================================
# ITERATOR INTERFACE
# ============================================================

class Iterator:
    """Base iterator interface"""
    def has_next(self):
        raise NotImplementedError()

    def next(self):
        raise NotImplementedError()


# ============================================================
# ARRAY-BASED COLLECTION
# ============================================================

class ArrayCollection:
    """Collection backed by an array/list"""
    def __init__(self, items=None):
        self._items = items if items else []

    def add(self, item):
        self._items.append(item)

    def create_iterator(self):
        return ArrayIterator(self._items)


class ArrayIterator(Iterator):
    """Iterator for array-based collection"""
    def __init__(self, items):
        self._items = items
        self._index = 0

    def has_next(self):
        return self._index < len(self._items)

    def next(self):
        if not self.has_next():
            raise StopIteration()
        item = self._items[self._index]
        self._index += 1
        return item


# ============================================================
# LINKED LIST COLLECTION
# ============================================================

class Node:
    """Node for linked list"""
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListCollection:
    """Collection backed by a linked list"""
    def __init__(self):
        self._head = None
        self._tail = None
        self._size = 0

    def add(self, item):
        new_node = Node(item)
        if not self._head:
            self._head = new_node
            self._tail = new_node
        else:
            self._tail.next = new_node
            self._tail = new_node
        self._size += 1

    def create_iterator(self):
        return LinkedListIterator(self._head)


class LinkedListIterator(Iterator):
    """Iterator for linked list"""
    def __init__(self, head):
        self._current = head

    def has_next(self):
        return self._current is not None

    def next(self):
        if not self.has_next():
            raise StopIteration()
        data = self._current.data
        self._current = self._current.next
        return data


# ============================================================
# TREE COLLECTION (In-order traversal)
# ============================================================

class TreeNode:
    """Node for binary tree"""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTreeCollection:
    """Collection backed by a binary tree"""
    def __init__(self):
        self._root = None

    def add(self, item):
        """Add item to binary search tree"""
        if not self._root:
            self._root = TreeNode(item)
        else:
            self._add_recursive(self._root, item)

    def _add_recursive(self, node, item):
        if item < node.data:
            if node.left is None:
                node.left = TreeNode(item)
            else:
                self._add_recursive(node.left, item)
        else:
            if node.right is None:
                node.right = TreeNode(item)
            else:
                self._add_recursive(node.right, item)

    def create_iterator(self):
        return TreeIterator(self._root)


class TreeIterator(Iterator):
    """Iterator for binary tree (in-order traversal)"""
    def __init__(self, root):
        self._stack = []
        self._current = root
        self._traverse_left()

    def _traverse_left(self):
        """Traverse to leftmost node"""
        while self._current:
            self._stack.append(self._current)
            self._current = self._current.left

    def has_next(self):
        return len(self._stack) > 0

    def next(self):
        if not self.has_next():
            raise StopIteration()

        node = self._stack.pop()
        result = node.data

        # Move to right subtree
        if node.right:
            self._current = node.right
            self._traverse_left()

        return result


# ============================================================
# REVERSE ITERATOR
# ============================================================

class ReverseArrayIterator(Iterator):
    """Iterates array in reverse order"""
    def __init__(self, items):
        self._items = items
        self._index = len(items) - 1

    def has_next(self):
        return self._index >= 0

    def next(self):
        if not self.has_next():
            raise StopIteration()
        item = self._items[self._index]
        self._index -= 1
        return item


# ============================================================
# CLIENT CODE
# ============================================================

def print_items(collection, name):
    """Universal function that works with any collection"""
    print(f"\n{name}:")
    print("-" * 60)

    iterator = collection.create_iterator()
    items = []

    while iterator.has_next():
        items.append(str(iterator.next()))

    print(" → ".join(items))


if __name__ == "__main__":
    print("="*60)
    print("    Iterator Pattern - Different Collection Types")
    print("="*60)

    # Test 1: Array Collection
    print("\n1. ARRAY COLLECTION")
    print("="*60)
    array_coll = ArrayCollection()
    for item in ["Apple", "Banana", "Cherry", "Date", "Elderberry"]:
        array_coll.add(item)

    print_items(array_coll, "Forward iteration (Array)")

    # Reverse iteration
    print("\nReverse iteration (Array):")
    print("-" * 60)
    reverse_iter = ReverseArrayIterator(array_coll._items)
    items = []
    while reverse_iter.has_next():
        items.append(reverse_iter.next())
    print(" → ".join(items))

    # Test 2: Linked List Collection
    print("\n\n2. LINKED LIST COLLECTION")
    print("="*60)
    linked_coll = LinkedListCollection()
    for item in [10, 20, 30, 40, 50]:
        linked_coll.add(item)

    print_items(linked_coll, "Linked List iteration")

    # Test 3: Binary Tree Collection
    print("\n\n3. BINARY TREE COLLECTION (In-order traversal)")
    print("="*60)
    tree_coll = BinaryTreeCollection()
    for item in [50, 30, 70, 20, 40, 60, 80]:
        tree_coll.add(item)

    print("\nTree structure:")
    print("""
           50
          /  \\
        30    70
       / \\   / \\
      20 40 60 80
    """)

    print_items(tree_coll, "In-order traversal (sorted)")

    # Test 4: Same client code for all collections!
    print("\n\n4. UNIFORM INTERFACE DEMONSTRATION")
    print("="*60)
    print("\nThe SAME function works with ALL collection types:\n")

    collections = [
        (ArrayCollection(["Red", "Green", "Blue"]), "Array"),
        (LinkedListCollection(), "LinkedList"),
        (BinaryTreeCollection(), "Tree")
    ]

    # Add data to LinkedList
    for x in [100, 200, 300]:
        collections[1][0].add(x)

    # Add data to Tree
    for x in [5, 3, 7, 1, 9]:
        collections[2][0].add(x)

    # Print all using same function!
    for collection, name in collections:
        print_items(collection, name)

    print("\n\n" + "="*60)
    print("🔑 KEY BENEFITS:")
    print("="*60)
    print("""
1. UNIFORM ACCESS:
   ✓ Same iteration code for Array, LinkedList, Tree
   ✓ Client doesn't know internal structure

2. FLEXIBILITY:
   ✓ Can change collection type without changing client
   ✓ Array → LinkedList: Client code unchanged

3. MULTIPLE TRAVERSAL METHODS:
   ✓ Forward, reverse, in-order, pre-order, etc.
   ✓ Just create different iterator classes

4. ENCAPSULATION:
   ✓ Collection internals hidden
   ✓ Iterator knows how to traverse

5. SINGLE RESPONSIBILITY:
   ✓ Collection: store data
   ✓ Iterator: traverse data
   ✓ Client: use data
""")

    print("\n" + "="*60)
    print("💡 REAL-WORLD ANALOGY:")
    print("="*60)
    print("""
Think of a playlist:
- Songs can be stored in array, linked list, or database
- Player just needs "next()" and "has_next()"
- Player doesn't care how songs are stored
- Can have shuffle iterator, repeat iterator, etc.
""")
