"""
DECORATOR PATTERN - I/O Streams Example

This example is inspired by Java's I/O streams and Python's file wrappers.
It demonstrates how decorators can add functionality to data streams.

Real-world use: Python's gzip.open(), codecs.open() use decorator pattern
"""

import time


# ============================================================
# COMPONENT INTERFACE
# ============================================================

class DataStream:
    """Base interface for data streams"""
    def read(self):
        raise NotImplementedError()

    def write(self, data):
        raise NotImplementedError()


# ============================================================
# CONCRETE COMPONENT
# ============================================================

class FileStream(DataStream):
    """Concrete component - basic file stream"""
    def __init__(self, filename):
        self.filename = filename
        self.data = []

    def read(self):
        print(f"📄 Reading from {self.filename}")
        return "".join(self.data)

    def write(self, data):
        print(f"📄 Writing to {self.filename}: {len(data)} bytes")
        self.data.append(data)


class MemoryStream(DataStream):
    """Concrete component - in-memory stream"""
    def __init__(self):
        self.buffer = []

    def read(self):
        print(f"💾 Reading from memory")
        return "".join(self.buffer)

    def write(self, data):
        print(f"💾 Writing to memory: {len(data)} bytes")
        self.buffer.append(data)


# ============================================================
# DECORATOR BASE CLASS
# ============================================================

class StreamDecorator(DataStream):
    """Base decorator for streams"""
    def __init__(self, stream):
        self._stream = stream

    def read(self):
        return self._stream.read()

    def write(self, data):
        self._stream.write(data)


# ============================================================
# CONCRETE DECORATORS
# ============================================================

class BufferedStream(StreamDecorator):
    """
    Adds buffering to reduce I/O operations

    Real-world: Like BufferedReader/BufferedWriter in Java
    or io.BufferedWriter in Python
    """
    def __init__(self, stream, buffer_size=10):
        super().__init__(stream)
        self.buffer = []
        self.buffer_size = buffer_size

    def write(self, data):
        print(f"📦 Buffering data ({len(self.buffer)}/{self.buffer_size})...")
        self.buffer.append(data)

        if len(self.buffer) >= self.buffer_size:
            self._flush()

    def read(self):
        print(f"📦 Reading through buffer...")
        return self._stream.read()

    def _flush(self):
        print(f"📦 Flushing buffer ({len(self.buffer)} items)...")
        for item in self.buffer:
            self._stream.write(item)
        self.buffer.clear()

    def close(self):
        if self.buffer:
            self._flush()


class CompressedStream(StreamDecorator):
    """
    Adds compression to the stream

    Real-world: Like gzip.GzipFile in Python or GZIPOutputStream in Java
    """
    def write(self, data):
        print(f"🗜️  Compressing data ({len(data)} → {len(data)//2} bytes)...")
        compressed = self._compress(data)
        self._stream.write(compressed)

    def read(self):
        print(f"🗜️  Decompressing data...")
        compressed = self._stream.read()
        return self._decompress(compressed)

    def _compress(self, data):
        # Simplified compression (just truncate for demo)
        return f"[COMPRESSED:{len(data)}]" + data[:len(data)//2]

    def _decompress(self, data):
        # Simplified decompression
        if data.startswith("[COMPRESSED:"):
            return data.split("]", 1)[1] if "]" in data else data
        return data


class EncryptedStream(StreamDecorator):
    """
    Adds encryption to the stream

    Real-world: Like CipherInputStream/CipherOutputStream in Java
    """
    def __init__(self, stream, key="secret"):
        super().__init__(stream)
        self.key = key

    def write(self, data):
        print(f"🔐 Encrypting data with key '{self.key}'...")
        encrypted = self._encrypt(data)
        self._stream.write(encrypted)

    def read(self):
        print(f"🔐 Decrypting data with key '{self.key}'...")
        encrypted = self._stream.read()
        return self._decrypt(encrypted)

    def _encrypt(self, data):
        # Simplified encryption (reverse string for demo)
        return f"[ENCRYPTED:{self.key}]" + data[::-1]

    def _decrypt(self, data):
        # Simplified decryption
        if data.startswith(f"[ENCRYPTED:{self.key}]"):
            encrypted_part = data.replace(f"[ENCRYPTED:{self.key}]", "")
            return encrypted_part[::-1]
        return data


class LoggingStream(StreamDecorator):
    """
    Logs all stream operations

    Real-world: Useful for debugging, audit trails
    """
    def __init__(self, stream):
        super().__init__(stream)
        self.log = []

    def write(self, data):
        timestamp = time.strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] WRITE: {len(data)} bytes"
        self.log.append(log_entry)
        print(f"📝 {log_entry}")
        self._stream.write(data)

    def read(self):
        timestamp = time.strftime("%H:%M:%S")
        log_entry = f"[{timestamp}] READ"
        self.log.append(log_entry)
        print(f"📝 {log_entry}")
        return self._stream.read()

    def show_log(self):
        print("\n--- Stream Log ---")
        for entry in self.log:
            print(f"  {entry}")
        print("------------------\n")


class ChecksumStream(StreamDecorator):
    """
    Adds checksum verification for data integrity

    Real-world: Like CheckedInputStream/CheckedOutputStream in Java
    """
    def __init__(self, stream):
        super().__init__(stream)
        self.checksum = 0

    def write(self, data):
        checksum = self._calculate_checksum(data)
        self.checksum += checksum
        print(f"✓ Checksum: {checksum} (total: {self.checksum})")
        self._stream.write(data + f"[CRC:{checksum}]")

    def read(self):
        data = self._stream.read()
        # Verify checksum
        print(f"✓ Verifying checksum...")
        return data

    def _calculate_checksum(self, data):
        # Simple checksum (sum of character codes)
        return sum(ord(c) for c in data) % 256


class ThrottledStream(StreamDecorator):
    """
    Rate limits stream operations

    Real-world: Useful for bandwidth limiting, API rate limiting
    """
    def __init__(self, stream, delay=0.5):
        super().__init__(stream)
        self.delay = delay

    def write(self, data):
        print(f"⏱️  Throttling write (delay: {self.delay}s)...")
        time.sleep(self.delay)
        self._stream.write(data)

    def read(self):
        print(f"⏱️  Throttling read (delay: {self.delay}s)...")
        time.sleep(self.delay)
        return self._stream.read()


# ============================================================
# CLIENT CODE
# ============================================================

def demonstrate_stream(title, stream, data_to_write):
    """Helper to demonstrate stream operations"""
    print(f"\n{'='*60}")
    print(f"{title}")
    print(f"{'='*60}\n")

    # Write data
    print("WRITING:")
    stream.write(data_to_write)

    # Read data
    print("\nREADING:")
    result = stream.read()
    print(f"Result: {result}\n")


if __name__ == "__main__":
    print("="*60)
    print("     Decorator Pattern - I/O Streams Example")
    print("="*60)

    # Example 1: Basic file stream
    demonstrate_stream(
        "1. Basic File Stream (no decorators)",
        FileStream("data.txt"),
        "Hello, World!"
    )

    # Example 2: Buffered stream
    print("\n2. Buffered Stream")
    print("="*60)
    buffered = BufferedStream(FileStream("buffered.txt"), buffer_size=3)
    print("\nWriting 5 items (buffer size = 3):")
    buffered.write("item1")
    buffered.write("item2")
    buffered.write("item3")  # Buffer will flush here
    buffered.write("item4")
    buffered.write("item5")
    buffered.close()  # Flush remaining items

    # Example 3: Encrypted stream
    demonstrate_stream(
        "3. Encrypted Stream",
        EncryptedStream(FileStream("secret.txt"), key="mykey"),
        "Top secret message!"
    )

    # Example 4: Compressed stream
    demonstrate_stream(
        "4. Compressed Stream",
        CompressedStream(FileStream("compressed.txt")),
        "This is a long message that will be compressed to save space!"
    )

    # Example 5: Logged stream
    print("\n5. Logged Stream")
    print("="*60)
    logger = LoggingStream(FileStream("logged.txt"))
    logger.write("First message")
    logger.write("Second message")
    logger.read()
    logger.show_log()

    # Example 6: Multiple decorators (compressed + encrypted)
    demonstrate_stream(
        "6. Compressed AND Encrypted Stream",
        CompressedStream(
            EncryptedStream(
                FileStream("secure.txt"),
                key="secret123"
            )
        ),
        "Confidential data that needs compression and encryption!"
    )

    # Example 7: All features (like real-world I/O)
    print("\n7. Fully Featured Stream (All Decorators)")
    print("="*60)
    print("\nSimilar to: gzip.open(file, 'wb', compresslevel=9)")
    print("or: codecs.open(file, 'w', encoding='utf-8')\n")

    full_stream = LoggingStream(
                    ChecksumStream(
                        CompressedStream(
                            EncryptedStream(
                                BufferedStream(
                                    FileStream("full_featured.txt"),
                                    buffer_size=2
                                ),
                                key="masterkey"
                            )
                        )
                    )
                  )

    print("WRITING:")
    full_stream.write("Message 1")
    full_stream.write("Message 2")

    # Close buffered stream
    full_stream._stream._stream._stream._stream.close()

    print("\n" + "="*60)
    print("🔑 KEY CONCEPTS (Python I/O Streams):")
    print("="*60)
    print("""
Python uses decorator pattern for file I/O:

1. open('file.txt')              → Basic file stream
2. gzip.open('file.gz')          → Compressed decorator
3. codecs.open('file', 'utf-8')  → Encoding decorator
4. io.BufferedWriter(stream)     → Buffering decorator

You can stack them:
  gzip.open(io.BufferedWriter(open('file.gz', 'wb')))

Each layer adds functionality without modifying the base stream!
""")
