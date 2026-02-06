"""
Singleton Pattern - Basic Implementations
=========================================

This module demonstrates various ways to implement the Singleton pattern in Python,
including thread-safe implementations.

The Singleton pattern ensures a class has only one instance and provides a global
point of access to it.
"""

import threading
from typing import Optional


# Approach 1: Classic Singleton with __new__
class ClassicSingleton:
    """
    Classic singleton implementation using __new__.
    Thread-safe with lock.
    """
    _instance: Optional['ClassicSingleton'] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                # Double-checked locking pattern
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # This will be called every time, so be careful with initialization
        if not hasattr(self, '_initialized'):
            self._initialized = True
            self.value = None

    def set_value(self, value):
        self.value = value

    def get_value(self):
        return self.value


# Approach 2: Singleton using Metaclass
class SingletonMeta(type):
    """
    Thread-safe Singleton metaclass implementation.
    Any class using this as metaclass will be a singleton.
    """
    _instances = {}
    _lock: threading.Lock = threading.Lock()

    def __call__(cls, *args, **kwargs):
        if cls not in cls._instances:
            with cls._lock:
                # Double-checked locking
                if cls not in cls._instances:
                    instance = super().__call__(*args, **kwargs)
                    cls._instances[cls] = instance
        return cls._instances[cls]


class MetaclassSingleton(metaclass=SingletonMeta):
    """
    Example class using SingletonMeta.
    """
    def __init__(self, name: str = "Default"):
        # Only initialized once
        self.name = name
        self.data = []

    def add_data(self, item):
        self.data.append(item)

    def get_data(self):
        return self.data


# Approach 3: Decorator-based Singleton
def singleton(cls):
    """
    Singleton decorator. Thread-safe implementation.
    """
    instances = {}
    lock = threading.Lock()

    def get_instance(*args, **kwargs):
        if cls not in instances:
            with lock:
                if cls not in instances:
                    instances[cls] = cls(*args, **kwargs)
        return instances[cls]

    return get_instance


@singleton
class DecoratorSingleton:
    """
    Example class using @singleton decorator.
    """
    def __init__(self, config: str = "default"):
        self.config = config
        self.counter = 0

    def increment(self):
        self.counter += 1

    def get_counter(self):
        return self.counter


# Approach 4: Module-level Singleton (Pythonic way)
class _ModuleSingleton:
    """
    Private class - the actual singleton implementation.
    """
    def __init__(self):
        self.settings = {}

    def set_setting(self, key, value):
        self.settings[key] = value

    def get_setting(self, key, default=None):
        return self.settings.get(key, default)

    def clear_settings(self):
        self.settings.clear()


# Module-level instance - this is the Pythonic singleton
module_singleton = _ModuleSingleton()


# Approach 5: Simple Class Variable Singleton (Not thread-safe by default)
class SimpleClassSingleton:
    """
    Simple singleton using class variable.
    WARNING: Not thread-safe without modifications.
    """
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        if not hasattr(self, 'initialized'):
            self.initialized = True
            self.state = "initialized"


# Approach 6: Thread-safe Singleton with __init__ control
class ControlledInitSingleton:
    """
    Singleton that controls initialization to happen only once.
    """
    _instance: Optional['ControlledInitSingleton'] = None
    _lock: threading.Lock = threading.Lock()
    _initialized: bool = False

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, initial_value: str = "default"):
        # Ensure initialization happens only once
        if not ControlledInitSingleton._initialized:
            with ControlledInitSingleton._lock:
                if not ControlledInitSingleton._initialized:
                    self.value = initial_value
                    self.timestamp = None
                    ControlledInitSingleton._initialized = True

    def update_value(self, new_value: str):
        self.value = new_value
        import datetime
        self.timestamp = datetime.datetime.now()


def demonstrate_singletons():
    """
    Demonstrate all singleton implementations.
    """
    print("=" * 70)
    print("SINGLETON PATTERN DEMONSTRATIONS")
    print("=" * 70)

    # 1. Classic Singleton
    print("\n1. Classic Singleton (__new__ method):")
    print("-" * 50)
    s1 = ClassicSingleton()
    s1.set_value("First instance")
    s2 = ClassicSingleton()
    print(f"s1 value: {s1.get_value()}")
    print(f"s2 value: {s2.get_value()}")
    print(f"s1 is s2: {s1 is s2}")
    print(f"id(s1): {id(s1)}, id(s2): {id(s2)}")

    # 2. Metaclass Singleton
    print("\n2. Metaclass Singleton:")
    print("-" * 50)
    m1 = MetaclassSingleton("First")
    m1.add_data("item1")
    m2 = MetaclassSingleton("Second")  # This name is ignored
    m2.add_data("item2")
    print(f"m1 name: {m1.name}")
    print(f"m2 name: {m2.name}")
    print(f"m1 data: {m1.get_data()}")
    print(f"m2 data: {m2.get_data()}")
    print(f"m1 is m2: {m1 is m2}")

    # 3. Decorator Singleton
    print("\n3. Decorator Singleton:")
    print("-" * 50)
    d1 = DecoratorSingleton("config1")
    d1.increment()
    d2 = DecoratorSingleton("config2")  # This config is ignored
    d2.increment()
    print(f"d1 config: {d1.config}")
    print(f"d2 config: {d2.config}")
    print(f"d1 counter: {d1.get_counter()}")
    print(f"d2 counter: {d2.get_counter()}")
    print(f"d1 is d2: {d1 is d2}")

    # 4. Module-level Singleton
    print("\n4. Module-level Singleton (Pythonic):")
    print("-" * 50)
    module_singleton.set_setting("app_name", "MyApp")
    module_singleton.set_setting("version", "1.0.0")
    print(f"Settings: {module_singleton.settings}")
    print("This is the recommended Pythonic approach!")

    # 5. Simple Class Singleton
    print("\n5. Simple Class Variable Singleton:")
    print("-" * 50)
    sc1 = SimpleClassSingleton()
    sc2 = SimpleClassSingleton()
    sc1.state = "modified"
    print(f"sc1 state: {sc1.state}")
    print(f"sc2 state: {sc2.state}")
    print(f"sc1 is sc2: {sc1 is sc2}")

    # 6. Controlled Init Singleton
    print("\n6. Controlled Initialization Singleton:")
    print("-" * 50)
    ci1 = ControlledInitSingleton("first_value")
    ci2 = ControlledInitSingleton("second_value")  # Ignored
    print(f"ci1 value: {ci1.value}")
    print(f"ci2 value: {ci2.value}")
    print(f"ci1 is ci2: {ci1 is ci2}")
    ci2.update_value("updated")
    print(f"After update - ci1 value: {ci1.value}")
    print(f"After update - ci2 value: {ci2.value}")


def test_thread_safety():
    """
    Test thread safety of singleton implementations.
    """
    print("\n" + "=" * 70)
    print("THREAD SAFETY TEST")
    print("=" * 70)

    results = []

    def create_classic_singleton():
        instance = ClassicSingleton()
        results.append(id(instance))

    # Create 10 threads trying to create singleton instances
    threads = []
    for _ in range(10):
        thread = threading.Thread(target=create_classic_singleton)
        threads.append(thread)
        thread.start()

    # Wait for all threads to complete
    for thread in threads:
        thread.join()

    # Check if all instances have the same ID
    unique_ids = set(results)
    print(f"\nCreated {len(results)} instances across {len(threads)} threads")
    print(f"Unique instance IDs: {len(unique_ids)}")
    print(f"Thread-safe: {len(unique_ids) == 1}")

    if len(unique_ids) == 1:
        print("SUCCESS: All threads got the same singleton instance!")
    else:
        print("FAILURE: Multiple instances were created!")


if __name__ == "__main__":
    demonstrate_singletons()
    test_thread_safety()
