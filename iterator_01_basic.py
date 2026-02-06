"""
ITERATOR PATTERN - Basic Tutorial Example

The Iterator Pattern provides a way to access elements of a collection
sequentially without exposing its underlying representation.

Real-world analogy: A TV remote's channel button. You can go through
channels one by one without knowing how channels are stored internally
(array, linked list, database, etc.).

Key Concept: Separate the traversal logic from the collection itself.
"""

# ============================================================
# ITERATOR INTERFACE
# ============================================================

class Iterator:
    """Iterator interface - defines how to traverse"""
    def has_next(self):
        """Returns True if there are more elements"""
        raise NotImplementedError()

    def next(self):
        """Returns the next element"""
        raise NotImplementedError()


# ============================================================
# COLLECTION INTERFACE
# ============================================================

class Collection:
    """Collection interface - defines how to get an iterator"""
    def create_iterator(self):
        """Returns an iterator for this collection"""
        raise NotImplementedError()


# ============================================================
# CONCRETE ITERATOR
# ============================================================

class BookIterator(Iterator):
    """Concrete iterator for books"""
    def __init__(self, books):
        self._books = books
        self._position = 0

    def has_next(self):
        return self._position < len(self._books)

    def next(self):
        if not self.has_next():
            raise StopIteration("No more books!")

        book = self._books[self._position]
        self._position += 1
        return book


# ============================================================
# CONCRETE COLLECTION
# ============================================================

class BookCollection(Collection):
    """Concrete collection - stores books"""
    def __init__(self):
        self._books = []

    def add_book(self, book):
        self._books.append(book)

    def create_iterator(self):
        return BookIterator(self._books)

    def get_count(self):
        return len(self._books)


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*60)
    print("        Iterator Pattern - Basic Book Collection")
    print("="*60 + "\n")

    # Create a book collection
    library = BookCollection()
    library.add_book("1984 by George Orwell")
    library.add_book("To Kill a Mockingbird by Harper Lee")
    library.add_book("The Great Gatsby by F. Scott Fitzgerald")
    library.add_book("Pride and Prejudice by Jane Austen")
    library.add_book("The Catcher in the Rye by J.D. Salinger")

    print(f"Library has {library.get_count()} books\n")

    # Method 1: Using the iterator manually
    print("METHOD 1: Using iterator manually")
    print("-" * 60)

    iterator = library.create_iterator()
    count = 1

    while iterator.has_next():
        book = iterator.next()
        print(f"{count}. {book}")
        count += 1

    print("\n" + "="*60)

    # Method 2: Create a new iterator (iterators are independent)
    print("\nMETHOD 2: Multiple independent iterators")
    print("-" * 60)

    iter1 = library.create_iterator()
    iter2 = library.create_iterator()

    print("Iterator 1 - First book:", iter1.next())
    print("Iterator 2 - First book:", iter2.next())
    print("Iterator 1 - Second book:", iter1.next())
    print("Iterator 2 - Second book:", iter2.next())

    print("\n✓ Notice: Each iterator maintains its own position!")

    print("\n" + "="*60)

    # Method 3: Helper function to use iterator
    print("\nMETHOD 3: Using a helper function")
    print("-" * 60)

    def print_collection(collection):
        """Helper function that works with any collection"""
        iterator = collection.create_iterator()
        index = 1

        while iterator.has_next():
            item = iterator.next()
            print(f"  [{index}] {item}")
            index += 1

    print_collection(library)

    print("\n" + "="*60)
    print("🔑 KEY CONCEPTS:")
    print("="*60)
    print("""
1. SEPARATION OF CONCERNS:
   - Collection stores data
   - Iterator handles traversal
   - Client doesn't know internal structure

2. UNIFORM ACCESS:
   - Same iteration interface for different collections
   - Client code doesn't change if collection type changes

3. MULTIPLE ITERATORS:
   - Can have multiple iterators on same collection
   - Each iterator maintains its own position

4. ENCAPSULATION:
   - Collection's internal structure is hidden
   - Can change from array to linked list without affecting clients

5. SINGLE RESPONSIBILITY:
   - Collection: store data
   - Iterator: traverse data
""")
