"""
OBSERVER PATTERN - Advanced Concepts

This example explores advanced variations of the pattern:

1. PUSH vs PULL MODEL - How data flows from subject to observer
2. WEAK REFERENCES - Avoiding memory leaks
3. PROPERTY OBSERVER - Automatic notification on attribute changes
4. OBSERVER WITH FILTERING - Observers only get relevant notifications
"""

from abc import ABC, abstractmethod
import weakref


# ============================================================
# APPROACH 1: PUSH vs PULL MODEL
# ============================================================

# --- PUSH MODEL: Subject sends data to observers ---
class PushSubject:
    """Push model - sends all relevant data in the notification"""
    def __init__(self, name):
        self.name = name
        self._observers = []
        self._temperature = 0
        self._humidity = 0

    def attach(self, observer):
        self._observers.append(observer)

    def set_measurements(self, temperature, humidity):
        self._temperature = temperature
        self._humidity = humidity
        # PUSH: Send data directly to observers
        for observer in self._observers:
            observer.update(temperature=temperature, humidity=humidity)


class PushObserver:
    """Receives pushed data - no need to query the subject"""
    def __init__(self, name):
        self.name = name

    def update(self, temperature, humidity):
        print(f"  [{self.name}] Received: {temperature}°C, {humidity}% humidity")


# --- PULL MODEL: Observer queries the subject for data ---
class PullSubject:
    """Pull model - notifies observers, they pull what they need"""
    def __init__(self, name):
        self.name = name
        self._observers = []
        self.temperature = 0
        self.humidity = 0
        self.pressure = 0

    def attach(self, observer):
        self._observers.append(observer)

    def set_measurements(self, temperature, humidity, pressure):
        self.temperature = temperature
        self.humidity = humidity
        self.pressure = pressure
        # PULL: Just notify, observers pull what they need
        for observer in self._observers:
            observer.update(self)


class TemperatureDisplay:
    """Only pulls temperature from the subject"""
    def __init__(self, name):
        self.name = name

    def update(self, subject):
        # PULL: Only get what we need
        print(f"  [{self.name}] Temperature: {subject.temperature}°C")


class FullWeatherDisplay:
    """Pulls all data from the subject"""
    def __init__(self, name):
        self.name = name

    def update(self, subject):
        # PULL: Get everything
        print(f"  [{self.name}] {subject.temperature}°C, "
              f"{subject.humidity}%, {subject.pressure} hPa")


# ============================================================
# APPROACH 2: WEAK REFERENCES (Avoid memory leaks)
# ============================================================

class SafeSubject:
    """Uses weak references so observers can be garbage collected"""
    def __init__(self, name):
        self.name = name
        self._observers = []

    def attach(self, observer):
        """Store a weak reference to the observer"""
        self._observers.append(weakref.ref(observer))

    def notify(self, message):
        """Notify alive observers, clean up dead references"""
        alive = []
        for ref in self._observers:
            observer = ref()  # Dereference
            if observer is not None:
                observer.on_notify(message)
                alive.append(ref)
            else:
                print(f"  [SafeSubject] Cleaned up dead reference")
        self._observers = alive


class SafeObserver:
    """Observer that can be garbage collected without explicit detach"""
    def __init__(self, name):
        self.name = name

    def on_notify(self, message):
        print(f"  [{self.name}] Received: {message}")


# ============================================================
# APPROACH 3: PROPERTY OBSERVER (Python descriptor magic)
# ============================================================

class ObservableProperty:
    """Descriptor that auto-notifies on property changes"""
    def __init__(self, name, default=None):
        self.name = name
        self.default = default

    def __set_name__(self, owner, name):
        self.attr_name = f"_{name}"

    def __get__(self, obj, objtype=None):
        if obj is None:
            return self
        return getattr(obj, self.attr_name, self.default)

    def __set__(self, obj, value):
        old_value = getattr(obj, self.attr_name, self.default)
        setattr(obj, self.attr_name, value)
        if old_value != value and hasattr(obj, '_notify_change'):
            obj._notify_change(self.name, old_value, value)


class ObservableModel:
    """Base class that supports property observation"""
    def __init__(self):
        self._property_observers = {}

    def observe(self, property_name, callback):
        """Watch a specific property for changes"""
        if property_name not in self._property_observers:
            self._property_observers[property_name] = []
        self._property_observers[property_name].append(callback)

    def _notify_change(self, property_name, old_value, new_value):
        """Called automatically when an ObservableProperty changes"""
        if property_name in self._property_observers:
            for callback in self._property_observers[property_name]:
                callback(property_name, old_value, new_value)


class UserProfile(ObservableModel):
    """User profile with observable properties"""
    name = ObservableProperty("name", "")
    email = ObservableProperty("email", "")
    status = ObservableProperty("status", "offline")


if __name__ == "__main__":
    print("=== Observer Pattern - Advanced Concepts ===\n")

    # ---- Push vs Pull Demo ----
    print("1. PUSH MODEL")
    print("=" * 50)
    push_station = PushSubject("Weather Station")
    push_station.attach(PushObserver("Display A"))
    push_station.attach(PushObserver("Display B"))

    push_station.set_measurements(25.5, 65)
    print("  → Observers receive ALL data whether they need it or not")

    print(f"\n2. PULL MODEL")
    print("=" * 50)
    pull_station = PullSubject("Weather Station")
    pull_station.attach(TemperatureDisplay("Temp Only"))
    pull_station.attach(FullWeatherDisplay("Full Display"))

    pull_station.set_measurements(25.5, 65, 1013)
    print("  → Each observer pulls only the data it needs")

    # ---- Weak References Demo ----
    print(f"\n\n3. WEAK REFERENCES")
    print("=" * 50)
    safe_subject = SafeSubject("News Feed")

    observer_a = SafeObserver("Observer A")
    observer_b = SafeObserver("Observer B")

    safe_subject.attach(observer_a)
    safe_subject.attach(observer_b)

    print("Both observers alive:")
    safe_subject.notify("Breaking news!")

    # Delete observer_b - it should be garbage collected
    del observer_b
    print("\nAfter deleting Observer B:")
    safe_subject.notify("Another update!")
    print("  → Dead references are automatically cleaned up")

    # ---- Property Observer Demo ----
    print(f"\n\n4. PROPERTY OBSERVER")
    print("=" * 50)
    user = UserProfile()

    # Watch specific properties
    user.observe("name", lambda prop, old, new:
        print(f"  [Audit] {prop}: '{old}' → '{new}'"))

    user.observe("status", lambda prop, old, new:
        print(f"  [UI] Status changed: {old} → {new}"))

    user.observe("status", lambda prop, old, new:
        print(f"  [Chat] Broadcast status: {new}"))

    print("Changing user properties:")
    user.name = "Alice"
    user.email = "alice@example.com"  # No observer for email - silent
    user.status = "online"
    user.status = "busy"
    user.name = "Alice Smith"

    print("\n" + "=" * 60)
    print("\n📚 SUMMARY:\n")
    print("Push Model:")
    print("  ✓ Simple, observer gets everything at once")
    print("  ✗ May send unnecessary data")

    print("\nPull Model:")
    print("  ✓ Observers get only what they need")
    print("  ✗ Observers need a reference to the subject")

    print("\nWeak References:")
    print("  ✓ Prevents memory leaks from forgotten subscriptions")
    print("  ✓ Observers garbage collected without explicit detach")

    print("\nProperty Observer:")
    print("  ✓ Most granular - watch individual properties")
    print("  ✓ Pythonic approach using descriptors")
    print("=" * 60)
