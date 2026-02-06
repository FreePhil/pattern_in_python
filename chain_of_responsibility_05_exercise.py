"""
CHAIN OF RESPONSIBILITY PATTERN - Practice Exercise

Try to solve this exercise yourself before looking at the solution!

SCENARIO:
You're building a logging system for an application. Log messages have
different severity levels (DEBUG, INFO, WARNING, ERROR, CRITICAL).
Each log handler processes messages at or above its level and passes
them along the chain.

REQUIREMENTS:
1. Create handler classes for each log level
2. Each handler should process messages at its level or above
3. Messages should flow through the chain so multiple handlers can act
4. The chain should be: Console -> File -> Email (for critical alerts)

Run this file to see the expected output!
"""

from abc import ABC, abstractmethod


# ============================================================
# EXISTING CODE (Don't modify these classes)
# ============================================================

class LogLevel:
    """Log severity levels"""
    DEBUG = 1
    INFO = 2
    WARNING = 3
    ERROR = 4
    CRITICAL = 5

    NAMES = {1: "DEBUG", 2: "INFO", 3: "WARNING", 4: "ERROR", 5: "CRITICAL"}

    @staticmethod
    def name(level):
        return LogLevel.NAMES.get(level, "UNKNOWN")


class LogMessage:
    """Represents a log message"""
    def __init__(self, level, message):
        self.level = level
        self.message = message

    def __str__(self):
        return f"[{LogLevel.name(self.level)}] {self.message}"


# ============================================================
# TARGET INTERFACE (Base handler)
# ============================================================

class LogHandler(ABC):
    """
    Base log handler with chain support.

    Each handler has a minimum level it cares about.
    If the message meets the level, it processes it.
    The message is ALWAYS passed to the next handler
    (unlike classic CoR where the chain stops).
    """
    def __init__(self, level):
        self.level = level
        self._next = None

    def set_next(self, handler):
        """Set the next handler in the chain"""
        self._next = handler
        return handler

    def handle(self, log_message):
        """Process if level matches, then always pass along"""
        if log_message.level >= self.level:
            self.write(log_message)
        if self._next:
            self._next.handle(log_message)

    @abstractmethod
    def write(self, log_message):
        """Write the log message - implement in subclasses"""
        pass


# ============================================================
# YOUR TASK: Create log handlers below!
# ============================================================

class ConsoleHandler(LogHandler):
    """
    TODO: Handle DEBUG and above - print to console

    Hints:
    - Set level to LogLevel.DEBUG in __init__
    - write() should print the message to console
    - Format: "  [CONSOLE] [LEVEL] message"
    """
    def __init__(self):
        super().__init__(LogLevel.DEBUG)

    def write(self, log_message):
        print(f"  [CONSOLE] {log_message}")


class FileHandler(LogHandler):
    """
    TODO: Handle WARNING and above - write to file

    Hints:
    - Set level to LogLevel.WARNING in __init__
    - write() should simulate writing to a file
    - Store messages in a list (self.log_file)
    - Format: "  [FILE] Writing to log.txt: [LEVEL] message"
    """
    def __init__(self):
        super().__init__(LogLevel.WARNING)
        self.log_file = []  # Simulates a log file

    def write(self, log_message):
        self.log_file.append(str(log_message))
        print(f"  [FILE] Writing to log.txt: {log_message}")


class EmailHandler(LogHandler):
    """
    TODO: Handle CRITICAL only - send email alert

    Hints:
    - Set level to LogLevel.CRITICAL in __init__
    - write() should simulate sending an email
    - Store messages in a list (self.sent_emails)
    - Format: "  [EMAIL] Sending alert to admin@company.com: [LEVEL] message"
    """
    def __init__(self):
        super().__init__(LogLevel.CRITICAL)
        self.sent_emails = []  # Simulates sent emails

    def write(self, log_message):
        self.sent_emails.append(str(log_message))
        print(f"  [EMAIL] Sending alert to admin@company.com: {log_message}")


# ============================================================
# CLIENT CODE (Don't modify)
# ============================================================

class Application:
    """Application that uses the logging chain"""
    def __init__(self):
        # Build the chain: Console -> File -> Email
        self.console = ConsoleHandler()
        self.file = FileHandler()
        self.email = EmailHandler()

        self.console.set_next(self.file).set_next(self.email)

        # Entry point is the console handler
        self.logger = self.console

    def log(self, level, message):
        self.logger.handle(LogMessage(level, message))


# ============================================================
# TEST YOUR SOLUTION
# ============================================================

if __name__ == "__main__":
    print("=== Chain of Responsibility - Logging Exercise ===\n")

    app = Application()

    # Send messages at different levels
    print("Sending log messages through the chain:\n")

    print("--- DEBUG message ---")
    app.log(LogLevel.DEBUG, "Variable x = 42")

    print("\n--- INFO message ---")
    app.log(LogLevel.INFO, "User logged in successfully")

    print("\n--- WARNING message ---")
    app.log(LogLevel.WARNING, "Disk space below 20%")

    print("\n--- ERROR message ---")
    app.log(LogLevel.ERROR, "Failed to connect to database")

    print("\n--- CRITICAL message ---")
    app.log(LogLevel.CRITICAL, "System is shutting down unexpectedly!")

    # Verify results
    print("\n" + "=" * 60)
    print("VERIFICATION")
    print("=" * 60)

    print(f"\nFile handler captured {len(app.file.log_file)} messages:")
    for msg in app.file.log_file:
        print(f"  → {msg}")

    print(f"\nEmail handler sent {len(app.email.sent_emails)} alerts:")
    for msg in app.email.sent_emails:
        print(f"  → {msg}")

    print("\n✅ If you see the output above, your handlers work correctly!")

    print("\n" + "=" * 60)
    print("KEY LEARNING POINTS:")
    print("=" * 60)
    print("\n1. This is a PIPELINE variant of Chain of Responsibility:")
    print("   - Messages flow through ALL handlers (not just the first match)")
    print("   - Each handler decides independently whether to act")

    print("\n2. Each handler has a different threshold:")
    print("   - Console: DEBUG and above (everything)")
    print("   - File: WARNING and above")
    print("   - Email: CRITICAL only")

    print("\n3. A CRITICAL message triggers ALL THREE handlers:")
    print("   - Printed to console ✓")
    print("   - Written to file ✓")
    print("   - Sent via email ✓")

    print("\n4. Benefits:")
    print("   ✓ Easy to add new handlers (Slack, SMS, etc.)")
    print("   ✓ Each handler has single responsibility")
    print("   ✓ Chain order and composition are configurable")
    print("   ✓ Handlers are independent of each other")

    print("\n" + "=" * 60)
    print("\n🎯 Challenge: Try adding a SlackHandler that handles")
    print("   ERROR and above, sending notifications to a Slack channel.")
    print("   Insert it between FileHandler and EmailHandler in the chain.")
