"""
Singleton Pattern - Logger Implementation
==========================================

This module demonstrates a practical Logger singleton implementation with
different log levels, file output, and thread-safety.

A logger is a classic use case for the Singleton pattern because:
- You typically want one centralized logging instance
- Multiple parts of the application need to access it
- Logging should be coordinated to avoid race conditions
"""

import threading
import datetime
import os
from enum import Enum
from typing import Optional, TextIO


class LogLevel(Enum):
    """Enumeration for log levels."""
    DEBUG = 0
    INFO = 1
    WARNING = 2
    ERROR = 3
    CRITICAL = 4


class Logger:
    """
    Thread-safe Singleton Logger implementation.

    Features:
    - Multiple log levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    - Console and file output
    - Thread-safe operations
    - Timestamps for each log entry
    - Configurable formatting
    """

    _instance: Optional['Logger'] = None
    _lock: threading.Lock = threading.Lock()
    _initialized: bool = False

    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        """Initialize the logger (only happens once)."""
        if not Logger._initialized:
            with Logger._lock:
                if not Logger._initialized:
                    self.min_log_level = LogLevel.DEBUG
                    self.log_file: Optional[TextIO] = None
                    self.log_to_console = True
                    self.log_to_file = False
                    self._write_lock = threading.Lock()
                    Logger._initialized = True

    def configure(
        self,
        min_level: LogLevel = LogLevel.DEBUG,
        log_file_path: Optional[str] = None,
        log_to_console: bool = True
    ):
        """
        Configure the logger settings.

        Args:
            min_level: Minimum log level to record
            log_file_path: Path to log file (None to disable file logging)
            log_to_console: Whether to print logs to console
        """
        with self._write_lock:
            self.min_log_level = min_level
            self.log_to_console = log_to_console

            # Close existing file if open
            if self.log_file:
                self.log_file.close()
                self.log_file = None

            # Open new log file if specified
            if log_file_path:
                try:
                    # Create directory if it doesn't exist
                    os.makedirs(os.path.dirname(log_file_path), exist_ok=True)
                    self.log_file = open(log_file_path, 'a', encoding='utf-8')
                    self.log_to_file = True
                except Exception as e:
                    print(f"Error opening log file: {e}")
                    self.log_to_file = False
            else:
                self.log_to_file = False

    def _format_message(self, level: LogLevel, message: str) -> str:
        """
        Format a log message with timestamp and level.

        Args:
            level: Log level
            message: Log message

        Returns:
            Formatted log message
        """
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        thread_name = threading.current_thread().name
        return f"[{timestamp}] [{level.name:8}] [{thread_name:15}] {message}"

    def _write_log(self, level: LogLevel, message: str):
        """
        Internal method to write log message.

        Args:
            level: Log level
            message: Log message
        """
        if level.value < self.min_log_level.value:
            return

        formatted_message = self._format_message(level, message)

        with self._write_lock:
            # Write to console
            if self.log_to_console:
                # Color coding for different levels (ANSI colors)
                color_codes = {
                    LogLevel.DEBUG: '\033[36m',      # Cyan
                    LogLevel.INFO: '\033[32m',       # Green
                    LogLevel.WARNING: '\033[33m',    # Yellow
                    LogLevel.ERROR: '\033[31m',      # Red
                    LogLevel.CRITICAL: '\033[35m'    # Magenta
                }
                reset_code = '\033[0m'
                colored_message = f"{color_codes.get(level, '')}{formatted_message}{reset_code}"
                print(colored_message)

            # Write to file
            if self.log_to_file and self.log_file:
                self.log_file.write(formatted_message + '\n')
                self.log_file.flush()

    def debug(self, message: str):
        """Log a DEBUG level message."""
        self._write_log(LogLevel.DEBUG, message)

    def info(self, message: str):
        """Log an INFO level message."""
        self._write_log(LogLevel.INFO, message)

    def warning(self, message: str):
        """Log a WARNING level message."""
        self._write_log(LogLevel.WARNING, message)

    def error(self, message: str):
        """Log an ERROR level message."""
        self._write_log(LogLevel.ERROR, message)

    def critical(self, message: str):
        """Log a CRITICAL level message."""
        self._write_log(LogLevel.CRITICAL, message)

    def close(self):
        """Close the log file if open."""
        with self._write_lock:
            if self.log_file:
                self.log_file.close()
                self.log_file = None
                self.log_to_file = False

    def __del__(self):
        """Cleanup when logger is destroyed."""
        self.close()


# Alternative: Context-aware logger with context manager support
class ContextLogger(Logger):
    """
    Extended logger with context manager support for temporary configurations.
    """

    def temporary_level(self, level: LogLevel):
        """
        Context manager for temporary log level changes.

        Usage:
            with logger.temporary_level(LogLevel.ERROR):
                # Only errors will be logged here
                logger.debug("This won't appear")
                logger.error("This will appear")
        """
        return _TemporaryLogLevel(self, level)


class _TemporaryLogLevel:
    """Helper class for temporary log level context manager."""

    def __init__(self, logger: Logger, temp_level: LogLevel):
        self.logger = logger
        self.temp_level = temp_level
        self.original_level = None

    def __enter__(self):
        self.original_level = self.logger.min_log_level
        self.logger.min_log_level = self.temp_level
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.logger.min_log_level = self.original_level
        return False


def demonstrate_logger():
    """Demonstrate the Logger singleton."""
    print("=" * 70)
    print("LOGGER SINGLETON DEMONSTRATION")
    print("=" * 70)

    # Get logger instance
    logger = Logger()

    # Configure logger
    log_file = os.path.join(
        os.path.dirname(__file__),
        "logs",
        "application.log"
    )
    logger.configure(
        min_level=LogLevel.DEBUG,
        log_file_path=log_file,
        log_to_console=True
    )

    # Test that it's a singleton
    logger2 = Logger()
    print(f"\nLogger is singleton: {logger is logger2}")
    print(f"logger id: {id(logger)}, logger2 id: {id(logger2)}\n")

    # Log messages at different levels
    logger.debug("This is a debug message - detailed information for developers")
    logger.info("This is an info message - general information about program execution")
    logger.warning("This is a warning message - something unexpected but not critical")
    logger.error("This is an error message - something went wrong")
    logger.critical("This is a critical message - severe error, program may crash")

    # Change log level
    print("\n--- Changing log level to WARNING ---\n")
    logger.configure(min_level=LogLevel.WARNING)

    logger.debug("This debug message won't appear")
    logger.info("This info message won't appear")
    logger.warning("This warning message will appear")
    logger.error("This error message will appear")

    # Reset to DEBUG
    logger.configure(min_level=LogLevel.DEBUG)

    print(f"\nLog file created at: {log_file}")


def test_multithreaded_logging():
    """Test logger thread safety with concurrent logging."""
    print("\n" + "=" * 70)
    print("MULTITHREADED LOGGING TEST")
    print("=" * 70 + "\n")

    logger = Logger()
    logger.configure(min_level=LogLevel.DEBUG)

    def worker(worker_id: int, num_messages: int):
        """Worker function that logs messages."""
        thread_logger = Logger()  # Each thread gets the same singleton
        for i in range(num_messages):
            thread_logger.info(f"Worker {worker_id} - Message {i + 1}")
            thread_logger.debug(f"Worker {worker_id} - Debug info {i + 1}")

    # Create multiple threads
    threads = []
    num_workers = 5
    messages_per_worker = 3

    for i in range(num_workers):
        thread = threading.Thread(
            target=worker,
            args=(i + 1, messages_per_worker),
            name=f"Worker-{i + 1}"
        )
        threads.append(thread)
        thread.start()

    # Wait for all threads
    for thread in threads:
        thread.join()

    logger.info("All threads completed successfully")
    print("\n" + "=" * 70)
    print("Thread-safe logging completed successfully!")
    print("=" * 70)


def demonstrate_real_world_usage():
    """Demonstrate real-world logger usage patterns."""
    print("\n" + "=" * 70)
    print("REAL-WORLD USAGE EXAMPLE")
    print("=" * 70 + "\n")

    logger = Logger()

    # Simulate application startup
    logger.info("Application starting...")
    logger.debug("Loading configuration files")
    logger.debug("Initializing database connection")
    logger.info("Application initialized successfully")

    # Simulate some operations
    logger.info("Processing user request")
    logger.debug("Validating input parameters")
    logger.debug("Querying database")
    logger.info("Request processed successfully")

    # Simulate error scenarios
    logger.warning("Cache miss - fetching data from database")
    logger.error("Failed to connect to external API - retrying...")
    logger.info("Retry successful")

    # Simulate shutdown
    logger.info("Application shutting down")
    logger.debug("Closing database connections")
    logger.debug("Cleaning up resources")
    logger.info("Application terminated gracefully")


if __name__ == "__main__":
    demonstrate_logger()
    test_multithreaded_logging()
    demonstrate_real_world_usage()

    # Clean up
    logger = Logger()
    logger.close()
