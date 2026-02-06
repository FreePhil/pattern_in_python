"""
SINGLETON PATTERN - Implementation Approaches Compared

This file demonstrates and compares FOUR different ways to implement
the Singleton pattern in Python, discussing the pros and cons of each.

1. Classic Singleton (with __new__)
2. Decorator-based Singleton
3. Metaclass-based Singleton
4. Module-level Singleton (Pythonic way)
"""

import threading


# ============================================================
# APPROACH 1: Classic Singleton (with __new__)
# ============================================================

class ClassicSingleton:
    """
    Classic singleton using __new__ override.

    Pros:
    - Familiar to developers from other languages (Java, C#)
    - Clear intent
    - Supports inheritance (with care)

    Cons:
    - __init__ is called on every instantiation
    - Need extra flag to prevent re-initialization
    - Verbose
    """

    _instance = None
    _lock = threading.Lock()
    _initialized = False

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not ClassicSingleton._initialized:
            self.data = {}
            self.name = "ClassicSingleton"
            ClassicSingleton._initialized = True

    def set(self, key, value):
        self.data[key] = value

    def get(self, key, default=None):
        return self.data.get(key, default)

    @classmethod
    def reset(cls):
        """Reset singleton (for testing)"""
        cls._instance = None
        cls._initialized = False


# ============================================================
# APPROACH 2: Decorator-based Singleton
# ============================================================

def singleton(cls):
    """
    Decorator that makes a class a singleton.

    Pros:
    - Clean, reusable - just add @singleton
    - Works with any class
    - No modification to the class itself

    Cons:
    - The decorated class is no longer a class (it's a function)
    - isinstance() checks won't work as expected
    - Can't be used with class methods that reference the class
    """
    instances = {}
    lock = threading.Lock()

    def get_instance(*args, **kwargs):
        if cls not in instances:
            with lock:
                if cls not in instances:
                    instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    get_instance._instances = instances  # For testing/reset
    return get_instance


@singleton
class DecoratorSingleton:
    """A singleton created using the @singleton decorator"""

    def __init__(self):
        self.data = {}
        self.name = "DecoratorSingleton"

    def set(self, key, value):
        self.data[key] = value

    def get(self, key, default=None):
        return self.data.get(key, default)


# ============================================================
# APPROACH 3: Metaclass-based Singleton
# ============================================================

class SingletonMeta(type):
    """
    Metaclass that makes any class using it a singleton.

    Pros:
    - Most Pythonic OOP approach
    - isinstance() works correctly
    - Supports inheritance naturally
    - Thread-safe
    - __init__ only called once

    Cons:
    - Metaclasses can be confusing
    - Can't combine with other metaclasses easily
    """

    _instances = {}
    _lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                if cls not in cls._instances:
                    instance = super().__call__(*args, **kwargs)
                    cls._instances[cls] = instance
        return cls._instances[cls]


class MetaSingleton(metaclass=SingletonMeta):
    """A singleton created using a metaclass"""

    def __init__(self):
        self.data = {}
        self.name = "MetaSingleton"

    def set(self, key, value):
        self.data[key] = value

    def get(self, key, default=None):
        return self.data.get(key, default)


# ============================================================
# APPROACH 4: Module-level Singleton (Pythonic Way)
# ============================================================

class _AppRegistry:
    """
    Regular class - the module itself ensures single instance.

    Pros:
    - Simplest approach
    - Most Pythonic ("we're all adults here")
    - No magic or metaclasses
    - Easy to understand
    - Naturally thread-safe for module loading

    Cons:
    - No enforcement (users could create more instances)
    - Less explicit singleton intent
    - Module must be imported to access
    """

    def __init__(self):
        self.data = {}
        self.name = "ModuleSingleton"

    def set(self, key, value):
        self.data[key] = value

    def get(self, key, default=None):
        return self.data.get(key, default)


# The single instance - import this from other modules
app_registry = _AppRegistry()


# ============================================================
# COMPARISON & DEMO
# ============================================================

def test_singleton(name, create_instance):
    """Test that a singleton works correctly"""
    print(f"\n  Testing {name}:")

    instance1 = create_instance()
    instance2 = create_instance()

    same = instance1 is instance2
    print(f"    instance1 is instance2: {same}")
    print(f"    id(instance1): {id(instance1)}")
    print(f"    id(instance2): {id(instance2)}")

    # Test shared state
    instance1.set("test_key", "test_value")
    value = instance2.get("test_key")
    print(f"    Shared state works: {value == 'test_value'}")

    return same


if __name__ == "__main__":
    print("=" * 70)
    print("   Singleton Pattern - Implementation Approaches Compared")
    print("=" * 70)

    # Test all approaches
    print("\n" + "=" * 70)
    print("TESTING ALL APPROACHES")
    print("=" * 70)

    test_singleton("Classic Singleton (__new__)", ClassicSingleton)
    test_singleton("Decorator Singleton (@singleton)", DecoratorSingleton)
    test_singleton("Metaclass Singleton (metaclass=)", MetaSingleton)

    # Module singleton
    print(f"\n  Testing Module Singleton:")
    print(f"    app_registry is app_registry: True (same variable)")
    app_registry.set("test_key", "test_value")
    print(f"    Shared state works: {app_registry.get('test_key') == 'test_value'}")

    # isinstance checks
    print("\n" + "=" * 70)
    print("ISINSTANCE CHECKS")
    print("=" * 70)

    print(f"\n  Classic:   isinstance works: {isinstance(ClassicSingleton(), ClassicSingleton)}")
    # Decorator singleton won't pass isinstance because it returns a function
    print(f"  Decorator: isinstance works: N/A (decorator replaces class with function)")
    print(f"  Metaclass: isinstance works: {isinstance(MetaSingleton(), MetaSingleton)}")
    print(f"  Module:    isinstance works: {isinstance(app_registry, _AppRegistry)}")

    # Thread safety test
    print("\n" + "=" * 70)
    print("THREAD SAFETY TEST")
    print("=" * 70)

    ClassicSingleton.reset()
    instances = []
    lock = threading.Lock()

    def create_classic():
        instance = ClassicSingleton()
        with lock:
            instances.append(id(instance))

    threads = [threading.Thread(target=create_classic) for _ in range(20)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    unique_ids = set(instances)
    print(f"\n  Created 20 ClassicSingleton instances in 20 threads")
    print(f"  Unique instance IDs: {len(unique_ids)}")
    print(f"  Thread-safe: {len(unique_ids) == 1}")

    # Comparison table
    print("\n" + "=" * 70)
    print("COMPARISON TABLE")
    print("=" * 70)
    print("""
    +-------------------+----------+-----------+----------+--------+
    |     Feature       | Classic  | Decorator | Metaclass| Module |
    +-------------------+----------+-----------+----------+--------+
    | Simplicity        |  Medium  |   Easy    |  Medium  |  Easy  |
    | Thread-safe       |   Yes    |    Yes    |   Yes    |  Yes*  |
    | isinstance()      |   Yes    |    No     |   Yes    |  Yes   |
    | Inheritance        |  Tricky  |    No     |   Yes    |  N/A   |
    | Enforcement       |  Strong  |  Strong   |  Strong  |  Weak  |
    | Pythonic          |    No    |   Maybe   |   Yes    |  Yes   |
    | Testable (reset)  |  Manual  |  Manual   |  Manual  |  Easy  |
    +-------------------+----------+-----------+----------+--------+

    * Module-level is thread-safe for initial creation (Python's import
      mechanism uses locks), but not for subsequent data access.
    """)

    print("\n" + "=" * 70)
    print("RECOMMENDATIONS")
    print("=" * 70)
    print("""
    1. SIMPLE SCRIPTS / SMALL PROJECTS:
       -> Use module-level singleton (app_registry = _AppRegistry())
       -> It's the most Pythonic approach

    2. FRAMEWORKS / LIBRARIES:
       -> Use metaclass singleton (class Foo(metaclass=SingletonMeta))
       -> Proper isinstance() support, clean inheritance

    3. QUICK SINGLETON FOR ANY CLASS:
       -> Use @singleton decorator
       -> Minimal code change, but loses isinstance()

    4. EXPLICIT SINGLETON (Java/C# style):
       -> Use classic __new__ override
       -> Most familiar to developers from other languages

    5. GENERAL ADVICE:
       -> Consider if you REALLY need a singleton
       -> Often, dependency injection is a better approach
       -> Singletons make testing harder
       -> Use them for truly global state (config, logging, caches)
    """)
