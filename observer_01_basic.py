"""
OBSERVER PATTERN - Basic Tutorial Example

The Observer Pattern defines a one-to-many dependency between objects
so that when one object (the Subject) changes state, all its dependents
(Observers) are notified and updated automatically.

Real-world analogy: A YouTube channel (Subject) and its subscribers
(Observers). When a new video is uploaded, all subscribers get notified.
"""

from abc import ABC, abstractmethod


# Subject (Observable) - The thing being watched
class Subject(ABC):
    """Base class for all subjects"""
    def __init__(self):
        self._observers = []

    def attach(self, observer):
        """Subscribe an observer"""
        if observer not in self._observers:
            self._observers.append(observer)
            print(f"  ✓ {observer.name} subscribed")

    def detach(self, observer):
        """Unsubscribe an observer"""
        self._observers.remove(observer)
        print(f"  ✗ {observer.name} unsubscribed")

    def notify(self):
        """Notify all observers of a state change"""
        for observer in self._observers:
            observer.update(self)


# Observer - The thing that watches
class Observer(ABC):
    """Base class for all observers"""
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def update(self, subject):
        """Called when the subject's state changes"""
        pass


# Concrete Subject - A YouTube channel
class YouTubeChannel(Subject):
    """A YouTube channel that notifies subscribers of new videos"""
    def __init__(self, channel_name):
        super().__init__()
        self.channel_name = channel_name
        self._latest_video = None

    @property
    def latest_video(self):
        return self._latest_video

    def upload_video(self, title):
        """Upload a new video and notify all subscribers"""
        print(f"\n📺 {self.channel_name} uploaded: '{title}'")
        self._latest_video = title
        self.notify()


# Concrete Observer 1 - Email subscriber
class EmailSubscriber(Observer):
    """Gets notified via email"""
    def update(self, subject):
        print(f"  📧 {self.name} received email: "
              f"New video from {subject.channel_name} - '{subject.latest_video}'")


# Concrete Observer 2 - Mobile subscriber
class MobileSubscriber(Observer):
    """Gets notified via mobile push notification"""
    def update(self, subject):
        print(f"  📱 {self.name} received push notification: "
              f"'{subject.latest_video}' is live!")


if __name__ == "__main__":
    print("=== Observer Pattern - Basic Example ===\n")

    # Create a channel (Subject)
    channel = YouTubeChannel("Python Tutorials")

    # Create subscribers (Observers)
    print("Setting up subscribers:")
    alice = EmailSubscriber("Alice")
    bob = MobileSubscriber("Bob")
    charlie = EmailSubscriber("Charlie")

    channel.attach(alice)
    channel.attach(bob)
    channel.attach(charlie)

    # Upload videos - all subscribers get notified
    channel.upload_video("Observer Pattern Explained")

    print("\n" + "=" * 50)

    channel.upload_video("Factory Pattern Deep Dive")

    print("\n" + "=" * 50)

    # Charlie unsubscribes
    print("\nCharlie unsubscribes:")
    channel.detach(charlie)

    # Only Alice and Bob get notified now
    channel.upload_video("Decorator Pattern Tutorial")

    print("\n" + "=" * 50)

    # Without observer - direct comparison
    print("\n\nWithout Observer Pattern, you'd need:")
    print("  channel.notify_email(alice)")
    print("  channel.notify_push(bob)")
    print("  # Hard-coded, tightly coupled, hard to extend!")
    print("\nWith Observer Pattern:")
    print("  channel.upload_video('title')  # All observers notified automatically!")
