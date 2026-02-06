"""
ADAPTER PATTERN - Logger Example (File-like Interface)

This example shows how to adapt different output mechanisms
(socket, file, console) to work with a Logger that expects
a file-like interface (with write() and flush() methods).

This builds on the logger.py example you already have.
"""

import sys
import socket


# Target Interface - Our logger expects file-like objects
class Logger:
    """Logger that works with any file-like object"""
    def __init__(self, file):
        self.file = file

    def log(self, message):
        self.file.write(message + '\n')
        self.file.flush()


# Adaptee 1 - Socket (doesn't have file-like interface)
# We need to adapt it to work with Logger

class SocketAdapter:
    """Adapter: Makes a socket work like a file"""
    def __init__(self, sock):
        self.sock = sock

    def write(self, message_and_newline):
        """Adapts socket.sendall() to file's write() method"""
        self.sock.sendall(message_and_newline.encode('utf-8'))

    def flush(self):
        """Sockets don't need flushing, but file interface expects it"""
        pass


# Adaptee 2 - Custom message queue
class MessageQueue:
    """A message queue with its own interface"""
    def __init__(self, name):
        self.name = name
        self.messages = []

    def enqueue(self, msg):
        """Add message to queue"""
        self.messages.append(msg)
        print(f"[Queue '{self.name}'] Enqueued: {msg.strip()}")

    def get_all(self):
        """Get all messages"""
        return self.messages.copy()


class MessageQueueAdapter:
    """Adapter: Makes MessageQueue work like a file"""
    def __init__(self, queue):
        self.queue = queue

    def write(self, message):
        """Adapts enqueue() to file's write() method"""
        self.queue.enqueue(message)

    def flush(self):
        """Message queue doesn't need flushing"""
        pass


# Adaptee 3 - Uppercase printer
class UppercasePrinter:
    """A printer that only prints uppercase text"""
    def print_upper(self, text):
        print(text.upper(), end='')


class UppercasePrinterAdapter:
    """Adapter: Makes UppercasePrinter work like a file"""
    def __init__(self, printer):
        self.printer = printer

    def write(self, message):
        """Adapts print_upper() to file's write() method"""
        self.printer.print_upper(message)

    def flush(self):
        """Not needed for printing"""
        pass


if __name__ == "__main__":
    print("=== Adapter Pattern - Logger Example ===\n")

    # Example 1: Logger with regular file (no adapter needed)
    print("1. Logging to stdout (standard file-like object):")
    logger1 = Logger(sys.stdout)
    logger1.log("This is a standard log message")

    print("\n" + "="*60 + "\n")

    # Example 2: Logger with socket using adapter
    print("2. Logging to socket (using adapter):")
    sock1, sock2 = socket.socketpair()

    socket_adapter = SocketAdapter(sock1)
    logger2 = Logger(socket_adapter)
    logger2.log("Message sent through socket!")

    # Receive and display what the socket got
    received = sock2.recv(512).decode('utf-8')
    print(f"Socket received: {received.strip()}")

    sock1.close()
    sock2.close()

    print("\n" + "="*60 + "\n")

    # Example 3: Logger with message queue using adapter
    print("3. Logging to message queue (using adapter):")
    queue = MessageQueue("LogQueue")
    queue_adapter = MessageQueueAdapter(queue)

    logger3 = Logger(queue_adapter)
    logger3.log("First log message")
    logger3.log("Second log message")
    logger3.log("Third log message")

    print(f"\nQueue contains {len(queue.get_all())} messages:")
    for i, msg in enumerate(queue.get_all(), 1):
        print(f"  {i}. {msg.strip()}")

    print("\n" + "="*60 + "\n")

    # Example 4: Logger with uppercase printer using adapter
    print("4. Logging with uppercase printer (using adapter):")
    printer = UppercasePrinter()
    printer_adapter = UppercasePrinterAdapter(printer)

    logger4 = Logger(printer_adapter)
    logger4.log("this message will be uppercase\n")

    print("\n" + "="*60)
    print("\nKey Point: All these different output mechanisms (socket,")
    print("queue, printer) work with Logger through adapters that")
    print("provide the file-like interface (write + flush).")
