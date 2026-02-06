"""
DECORATOR PATTERN - Real-World Notification System

Scenario: You have a notification system that sends basic notifications.
You want to add features like:
- Logging notifications
- Adding timestamps
- Priority marking
- Encryption
- Rate limiting

Without Decorator: Modify the original class (violates Open/Closed Principle)
With Decorator: Add features dynamically without changing the base class
"""

import time
from datetime import datetime


# ============================================================
# COMPONENT INTERFACE
# ============================================================

class Notifier:
    """Base interface for all notifiers"""
    def send(self, message):
        raise NotImplementedError()


# ============================================================
# CONCRETE COMPONENT
# ============================================================

class BasicNotifier(Notifier):
    """Basic notifier - just sends the message"""
    def send(self, message):
        result = f"[SENT] {message}"
        print(result)
        return result


# ============================================================
# DECORATOR BASE CLASS
# ============================================================

class NotifierDecorator(Notifier):
    """Base decorator for notifiers"""
    def __init__(self, notifier):
        self._notifier = notifier

    def send(self, message):
        return self._notifier.send(message)


# ============================================================
# CONCRETE DECORATORS
# ============================================================

class TimestampDecorator(NotifierDecorator):
    """Adds timestamp to notifications"""
    def send(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        timestamped_message = f"[{timestamp}] {message}"
        print(f"🕐 Adding timestamp: {timestamp}")
        return self._notifier.send(timestamped_message)


class LoggingDecorator(NotifierDecorator):
    """Logs all notifications to a file/console"""
    def __init__(self, notifier):
        super().__init__(notifier)
        self.log = []

    def send(self, message):
        print(f"📝 Logging notification...")
        self.log.append(f"LOG: {message}")
        return self._notifier.send(message)

    def show_logs(self):
        print("\n--- Notification Logs ---")
        for entry in self.log:
            print(f"  {entry}")
        print("-------------------------\n")


class PriorityDecorator(NotifierDecorator):
    """Adds priority level to notifications"""
    def __init__(self, notifier, priority="NORMAL"):
        super().__init__(notifier)
        self.priority = priority

    def send(self, message):
        priority_symbols = {
            "LOW": "🔵",
            "NORMAL": "🟢",
            "HIGH": "🟡",
            "CRITICAL": "🔴"
        }
        symbol = priority_symbols.get(self.priority, "⚪")
        priority_message = f"[{self.priority}] {symbol} {message}"
        print(f"⚡ Setting priority: {self.priority}")
        return self._notifier.send(priority_message)


class EncryptionDecorator(NotifierDecorator):
    """Encrypts notifications (simplified encryption for demo)"""
    def send(self, message):
        print(f"🔒 Encrypting message...")
        # Simple "encryption" for demo - reverse the string
        encrypted = message[::-1]
        encrypted_message = f"[ENCRYPTED] {encrypted}"
        return self._notifier.send(encrypted_message)


class RateLimitDecorator(NotifierDecorator):
    """Rate limits notifications (max 1 per second)"""
    def __init__(self, notifier, min_interval=1.0):
        super().__init__(notifier)
        self.min_interval = min_interval
        self.last_sent = 0

    def send(self, message):
        current_time = time.time()
        time_since_last = current_time - self.last_sent

        if time_since_last < self.min_interval:
            wait_time = self.min_interval - time_since_last
            print(f"⏱️  Rate limit: waiting {wait_time:.1f}s...")
            time.sleep(wait_time)

        self.last_sent = time.time()
        return self._notifier.send(message)


class RetryDecorator(NotifierDecorator):
    """Retries failed notifications"""
    def __init__(self, notifier, max_retries=3):
        super().__init__(notifier)
        self.max_retries = max_retries

    def send(self, message):
        print(f"🔄 Retry decorator active (max {self.max_retries} retries)")
        # In real implementation, would retry on failure
        return self._notifier.send(message)


class StatisticsDecorator(NotifierDecorator):
    """Tracks notification statistics"""
    def __init__(self, notifier):
        super().__init__(notifier)
        self.sent_count = 0
        self.total_length = 0

    def send(self, message):
        self.sent_count += 1
        self.total_length += len(message)
        print(f"📊 Stats: Message #{self.sent_count}, Total chars: {self.total_length}")
        return self._notifier.send(message)

    def show_stats(self):
        avg_length = self.total_length / self.sent_count if self.sent_count > 0 else 0
        print(f"\n--- Statistics ---")
        print(f"  Messages sent: {self.sent_count}")
        print(f"  Total characters: {self.total_length}")
        print(f"  Average length: {avg_length:.1f}")
        print("------------------\n")


# ============================================================
# CLIENT CODE
# ============================================================

class NotificationService:
    """High-level notification service"""
    def __init__(self, notifier):
        self.notifier = notifier

    def notify(self, message):
        print("\n" + "="*60)
        self.notifier.send(message)
        print("="*60)


if __name__ == "__main__":
    print("=== Decorator Pattern - Notification System ===\n")

    # Scenario 1: Basic notification
    print("\nSCENARIO 1: Basic notification (no decorators)")
    print("-" * 60)
    basic = BasicNotifier()
    service1 = NotificationService(basic)
    service1.notify("User John logged in")

    # Scenario 2: Notification with timestamp
    print("\n\nSCENARIO 2: Notification with timestamp")
    print("-" * 60)
    timestamped = TimestampDecorator(BasicNotifier())
    service2 = NotificationService(timestamped)
    service2.notify("User Jane logged out")

    # Scenario 3: Critical notification with priority and timestamp
    print("\n\nSCENARIO 3: Critical notification with priority")
    print("-" * 60)
    critical = PriorityDecorator(
                 TimestampDecorator(
                   BasicNotifier()
                 ),
                 priority="CRITICAL"
               )
    service3 = NotificationService(critical)
    service3.notify("Server CPU usage at 95%")

    # Scenario 4: Logged and encrypted notification
    print("\n\nSCENARIO 4: Logged and encrypted notification")
    print("-" * 60)
    logger = LoggingDecorator(BasicNotifier())
    encrypted_logged = EncryptionDecorator(logger)
    service4 = NotificationService(encrypted_logged)
    service4.notify("Confidential: Password reset requested")
    logger.show_logs()

    # Scenario 5: Full-featured notification (all decorators!)
    print("\n\nSCENARIO 5: Full-featured notification (all decorators)")
    print("-" * 60)
    stats = StatisticsDecorator(BasicNotifier())
    full_featured = TimestampDecorator(
                      PriorityDecorator(
                        RetryDecorator(
                          LoggingDecorator(
                            stats
                          )
                        ),
                        priority="HIGH"
                      )
                    )

    service5 = NotificationService(full_featured)
    service5.notify("Database backup completed successfully")
    service5.notify("Scheduled maintenance in 1 hour")

    stats.show_stats()

    # Scenario 6: Rate limited notifications
    print("\n\nSCENARIO 6: Rate limited notifications")
    print("-" * 60)
    rate_limited = RateLimitDecorator(
                     TimestampDecorator(
                       BasicNotifier()
                     ),
                     min_interval=0.5
                   )

    service6 = NotificationService(rate_limited)
    service6.notify("Message 1")
    service6.notify("Message 2")  # Will wait
    service6.notify("Message 3")  # Will wait

    print("\n\n" + "="*60)
    print("🔑 DECORATOR PATTERN BENEFITS:")
    print("="*60)
    print("""
1. OPEN/CLOSED PRINCIPLE:
   ✓ Open for extension (add new decorators)
   ✓ Closed for modification (don't change BasicNotifier)

2. SINGLE RESPONSIBILITY:
   ✓ Each decorator has one job
   ✓ Timestamp decorator only adds timestamps
   ✓ Logging decorator only logs

3. FLEXIBILITY:
   ✓ Add features dynamically at runtime
   ✓ Mix and match decorators as needed
   ✓ Stack decorators in any order

4. NO CLASS EXPLOSION:
   ✓ Instead of: BasicNotifier, TimestampedNotifier,
                 LoggedNotifier, TimestampedLoggedNotifier, etc.
   ✓ We have: BasicNotifier + individual decorators
   ✓ Combine decorators to get any combination!

5. REUSABILITY:
   ✓ Each decorator works with any notifier
   ✓ Can reuse decorators across different components
""")
