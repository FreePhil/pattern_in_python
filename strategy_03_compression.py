"""
Strategy Pattern - File Compression Example

This example demonstrates how the Strategy pattern can be used to implement
different file compression algorithms. Each compression algorithm has its own
strategy for compressing and decompressing files.

Key Concepts:
- Multiple compression algorithms with same interface
- Runtime selection of compression strategy
- Encapsulation of algorithm-specific logic
- Easy addition of new compression formats
"""

from abc import ABC, abstractmethod
from typing import Tuple, Dict
from dataclasses import dataclass
from datetime import datetime
import os


@dataclass
class CompressionResult:
    """Data class to hold compression results."""
    original_size: int
    compressed_size: int
    compression_ratio: float
    time_taken: float
    algorithm: str

    def __str__(self) -> str:
        return (f"Algorithm: {self.algorithm}\n"
                f"Original Size: {self.original_size:,} bytes\n"
                f"Compressed Size: {self.compressed_size:,} bytes\n"
                f"Compression Ratio: {self.compression_ratio:.2%}\n"
                f"Time Taken: {self.time_taken:.4f} seconds")


# Strategy Interface
class CompressionStrategy(ABC):
    """Abstract base class for all compression strategies."""

    @abstractmethod
    def compress(self, data: str) -> bytes:
        """Compress the data and return compressed bytes."""
        pass

    @abstractmethod
    def decompress(self, compressed_data: bytes) -> str:
        """Decompress the data and return original string."""
        pass

    @abstractmethod
    def get_algorithm_name(self) -> str:
        """Return the name of the compression algorithm."""
        pass

    @abstractmethod
    def get_file_extension(self) -> str:
        """Return the file extension for this compression type."""
        pass

    @abstractmethod
    def get_compression_level(self) -> int:
        """Return the compression level (1-9, where 9 is maximum)."""
        pass


# Concrete Strategy 1: ZIP Compression
class ZipCompressionStrategy(CompressionStrategy):
    """
    Strategy for ZIP compression.
    ZIP is widely supported and offers good compression with fast decompression.
    """

    def __init__(self, compression_level: int = 6):
        """
        Initialize ZIP compression strategy.

        Args:
            compression_level: Compression level (1-9), default is 6 (balanced)
        """
        self._compression_level = max(1, min(9, compression_level))

    def compress(self, data: str) -> bytes:
        """Compress data using ZIP algorithm (simulated)."""
        # In real implementation, would use zipfile module
        # Here we simulate compression

        print(f"  Using ZIP compression (level {self._compression_level})")
        print("  - Fast compression speed")
        print("  - Good compatibility")
        print("  - Medium compression ratio")

        # Simulate compression (in reality, use zipfile)
        encoded = data.encode('utf-8')

        # Simulate different compression based on level
        compression_factor = 0.3 + (0.05 * self._compression_level)
        simulated_size = int(len(encoded) * compression_factor)

        # Create simulated compressed data
        compressed = b'ZIP_HEADER' + encoded[:simulated_size]

        return compressed

    def decompress(self, compressed_data: bytes) -> str:
        """Decompress ZIP data (simulated)."""
        print("  Decompressing ZIP file...")

        # In reality, would use zipfile module
        # Here we simulate decompression
        if compressed_data.startswith(b'ZIP_HEADER'):
            # Remove header and decode
            data = compressed_data[10:]  # Remove 'ZIP_HEADER'
            # In simulation, we can't truly decompress, so return sample
            return "[Decompressed ZIP data]"

        raise ValueError("Invalid ZIP data")

    def get_algorithm_name(self) -> str:
        return "ZIP"

    def get_file_extension(self) -> str:
        return ".zip"

    def get_compression_level(self) -> int:
        return self._compression_level


# Concrete Strategy 2: RAR Compression
class RarCompressionStrategy(CompressionStrategy):
    """
    Strategy for RAR compression.
    RAR offers higher compression ratios but slower compression speed.
    """

    def __init__(self, compression_level: int = 8):
        """
        Initialize RAR compression strategy.

        Args:
            compression_level: Compression level (1-9), default is 8 (high compression)
        """
        self._compression_level = max(1, min(9, compression_level))
        self._solid_archive = compression_level >= 7

    def compress(self, data: str) -> bytes:
        """Compress data using RAR algorithm (simulated)."""
        print(f"  Using RAR compression (level {self._compression_level})")
        print("  - Slower compression speed")
        print("  - Better compression ratio")
        print(f"  - Solid archive: {self._solid_archive}")
        print("  - Advanced compression algorithms")

        encoded = data.encode('utf-8')

        # RAR typically achieves better compression than ZIP
        compression_factor = 0.2 + (0.03 * (9 - self._compression_level))
        if self._solid_archive:
            compression_factor *= 0.85  # Solid archives compress better

        simulated_size = int(len(encoded) * compression_factor)
        compressed = b'RAR_HEADER' + encoded[:simulated_size]

        return compressed

    def decompress(self, compressed_data: bytes) -> str:
        """Decompress RAR data (simulated)."""
        print("  Decompressing RAR file...")
        print("  (RAR decompression can be faster than compression)")

        if compressed_data.startswith(b'RAR_HEADER'):
            return "[Decompressed RAR data]"

        raise ValueError("Invalid RAR data")

    def get_algorithm_name(self) -> str:
        return "RAR"

    def get_file_extension(self) -> str:
        return ".rar"

    def get_compression_level(self) -> int:
        return self._compression_level


# Concrete Strategy 3: 7-Zip Compression
class SevenZipCompressionStrategy(CompressionStrategy):
    """
    Strategy for 7-Zip compression.
    7-Zip offers the best compression ratio but slowest compression speed.
    """

    def __init__(self, compression_level: int = 9):
        """
        Initialize 7-Zip compression strategy.

        Args:
            compression_level: Compression level (1-9), default is 9 (maximum)
        """
        self._compression_level = max(1, min(9, compression_level))
        self._use_lzma2 = compression_level >= 7

    def compress(self, data: str) -> bytes:
        """Compress data using 7-Zip algorithm (simulated)."""
        algorithm = "LZMA2" if self._use_lzma2 else "LZMA"

        print(f"  Using 7-Zip compression (level {self._compression_level})")
        print(f"  - Algorithm: {algorithm}")
        print("  - Slowest compression speed")
        print("  - Best compression ratio")
        print("  - High memory usage during compression")
        print("  - Open source format")

        encoded = data.encode('utf-8')

        # 7-Zip typically achieves the best compression
        compression_factor = 0.15 + (0.02 * (9 - self._compression_level))
        if self._use_lzma2:
            compression_factor *= 0.9  # LZMA2 is slightly better

        simulated_size = int(len(encoded) * compression_factor)
        compressed = b'7Z_HEADER' + encoded[:simulated_size]

        return compressed

    def decompress(self, compressed_data: bytes) -> str:
        """Decompress 7-Zip data (simulated)."""
        print("  Decompressing 7-Zip file...")
        print("  (Decompression is much faster than compression)")

        if compressed_data.startswith(b'7Z_HEADER'):
            return "[Decompressed 7-Zip data]"

        raise ValueError("Invalid 7-Zip data")

    def get_algorithm_name(self) -> str:
        return "7-Zip"

    def get_file_extension(self) -> str:
        return ".7z"

    def get_compression_level(self) -> int:
        return self._compression_level


# Context Class
class FileCompressor:
    """
    Context class that compresses files using a compression strategy.
    This class maintains a reference to a CompressionStrategy object.
    """

    def __init__(self, strategy: CompressionStrategy = None):
        """Initialize with an optional compression strategy."""
        self._strategy = strategy or ZipCompressionStrategy()

    def set_strategy(self, strategy: CompressionStrategy) -> None:
        """Change the compression strategy at runtime."""
        self._strategy = strategy
        print(f"\nCompression strategy set to: {self._strategy.get_algorithm_name()}")

    def compress_file(self, data: str, filename: str) -> CompressionResult:
        """Compress data and return compression results."""
        print("=" * 70)
        print(f"Compressing: {filename}")
        print("=" * 70)

        import time
        start_time = time.time()

        # Get original size
        original_size = len(data.encode('utf-8'))
        print(f"Original size: {original_size:,} bytes")

        # Compress using current strategy
        compressed_data = self._strategy.compress(data)
        compressed_size = len(compressed_data)

        # Calculate metrics
        time_taken = time.time() - start_time
        compression_ratio = 1 - (compressed_size / original_size)

        print(f"Compressed size: {compressed_size:,} bytes")
        print(f"Compression ratio: {compression_ratio:.2%}")
        print(f"Space saved: {original_size - compressed_size:,} bytes")

        result = CompressionResult(
            original_size=original_size,
            compressed_size=compressed_size,
            compression_ratio=compression_ratio,
            time_taken=time_taken,
            algorithm=self._strategy.get_algorithm_name()
        )

        # Simulate saving to file
        output_filename = filename + self._strategy.get_file_extension()
        print(f"Saved as: {output_filename}")

        return result

    def decompress_file(self, compressed_data: bytes) -> str:
        """Decompress data using current strategy."""
        print("\n" + "=" * 70)
        print("Decompressing file")
        print("=" * 70)

        return self._strategy.decompress(compressed_data)

    def get_current_strategy(self) -> str:
        """Return the name of current compression strategy."""
        return self._strategy.get_algorithm_name()


# Strategy Selector based on Requirements
class CompressionStrategySelector:
    """Helper class to select optimal compression strategy based on requirements."""

    @staticmethod
    def select_by_speed(priority: str = "balanced") -> CompressionStrategy:
        """
        Select compression strategy based on speed priority.

        Args:
            priority: 'fast', 'balanced', or 'maximum_compression'
        """
        if priority == "fast":
            print("Priority: Speed - Selecting ZIP (fast compression)")
            return ZipCompressionStrategy(compression_level=3)

        elif priority == "balanced":
            print("Priority: Balanced - Selecting ZIP (medium compression)")
            return ZipCompressionStrategy(compression_level=6)

        elif priority == "maximum_compression":
            print("Priority: Maximum Compression - Selecting 7-Zip")
            return SevenZipCompressionStrategy(compression_level=9)

        else:
            raise ValueError(f"Unknown priority: {priority}")

    @staticmethod
    def select_by_file_type(file_extension: str) -> CompressionStrategy:
        """Select compression strategy based on file type."""

        # Text files: benefit from maximum compression
        if file_extension in ['.txt', '.log', '.csv', '.json', '.xml', '.html']:
            print(f"File type {file_extension}: Text - Using 7-Zip for best ratio")
            return SevenZipCompressionStrategy()

        # Already compressed: use fast compression
        elif file_extension in ['.jpg', '.png', '.mp4', '.mp3']:
            print(f"File type {file_extension}: Pre-compressed - Using ZIP (fast)")
            return ZipCompressionStrategy(compression_level=1)

        # Archives: use RAR for good balance
        elif file_extension in ['.tar', '.iso']:
            print(f"File type {file_extension}: Archive - Using RAR (balanced)")
            return RarCompressionStrategy()

        # Default: balanced ZIP
        else:
            print(f"File type {file_extension}: Unknown - Using ZIP (balanced)")
            return ZipCompressionStrategy()

    @staticmethod
    def select_by_size(file_size_mb: float) -> CompressionStrategy:
        """Select compression strategy based on file size."""

        if file_size_mb < 10:
            print(f"File size {file_size_mb}MB: Small - Using 7-Zip (max compression)")
            return SevenZipCompressionStrategy()

        elif file_size_mb < 100:
            print(f"File size {file_size_mb}MB: Medium - Using RAR (balanced)")
            return RarCompressionStrategy()

        else:
            print(f"File size {file_size_mb}MB: Large - Using ZIP (fast)")
            return ZipCompressionStrategy(compression_level=4)


def demonstrate_compression_strategies():
    """Demonstrate different compression strategies."""

    print("=" * 70)
    print("STRATEGY PATTERN DEMONSTRATION - FILE COMPRESSION")
    print("=" * 70)

    # Sample data to compress
    sample_data = """
    This is a sample text file that we want to compress.
    It contains some repetitive text that should compress well.
    Repetitive text, repetitive text, repetitive text.
    Lorem ipsum dolor sit amet, consectetur adipiscing elit.
    """ * 20  # Make it larger for better demonstration

    compressor = FileCompressor()

    # Test each compression strategy
    strategies = [
        ("ZIP (Fast)", ZipCompressionStrategy(compression_level=3)),
        ("ZIP (Balanced)", ZipCompressionStrategy(compression_level=6)),
        ("ZIP (Maximum)", ZipCompressionStrategy(compression_level=9)),
        ("RAR (High)", RarCompressionStrategy(compression_level=8)),
        ("7-Zip (Maximum)", SevenZipCompressionStrategy(compression_level=9)),
    ]

    results = []

    for name, strategy in strategies:
        print(f"\n{'=' * 70}")
        print(f"Testing: {name}")
        print('=' * 70)

        compressor.set_strategy(strategy)
        result = compressor.compress_file(sample_data, "sample_document.txt")
        results.append((name, result))

    # Compare results
    print("\n" + "=" * 70)
    print("COMPRESSION COMPARISON")
    print("=" * 70)

    print(f"\n{'Algorithm':<20} {'Original':<12} {'Compressed':<12} {'Ratio':<10} {'Time':<10}")
    print("-" * 70)

    for name, result in results:
        print(f"{name:<20} {result.original_size:>10,}B {result.compressed_size:>10,}B "
              f"{result.compression_ratio:>8.1%} {result.time_taken:>8.4f}s")


def demonstrate_runtime_selection():
    """Demonstrate runtime strategy selection based on different criteria."""

    print("\n" + "=" * 70)
    print("RUNTIME STRATEGY SELECTION")
    print("=" * 70)

    sample_data = "Sample file content " * 100
    compressor = FileCompressor()

    # Scenario 1: Select by speed priority
    print("\n[SCENARIO 1: Speed Priority Selection]")
    print("-" * 70)

    for priority in ["fast", "balanced", "maximum_compression"]:
        print(f"\nPriority: {priority}")
        strategy = CompressionStrategySelector.select_by_speed(priority)
        compressor.set_strategy(strategy)
        compressor.compress_file(sample_data, f"file_{priority}.txt")

    # Scenario 2: Select by file type
    print("\n\n[SCENARIO 2: File Type-Based Selection]")
    print("-" * 70)

    file_types = ['.txt', '.jpg', '.tar', '.unknown']

    for file_type in file_types:
        print(f"\nFile type: {file_type}")
        strategy = CompressionStrategySelector.select_by_file_type(file_type)
        compressor.set_strategy(strategy)
        compressor.compress_file(sample_data, f"document{file_type}")

    # Scenario 3: Select by file size
    print("\n\n[SCENARIO 3: File Size-Based Selection]")
    print("-" * 70)

    file_sizes = [5, 50, 500]  # MB

    for size in file_sizes:
        print(f"\nFile size: {size}MB")
        strategy = CompressionStrategySelector.select_by_size(size)
        compressor.set_strategy(strategy)


def demonstrate_strategy_vs_conditionals():
    """Demonstrate why Strategy pattern is better than if/else conditionals."""

    print("\n" + "=" * 70)
    print("STRATEGY PATTERN VS IF/ELSE CONDITIONALS")
    print("=" * 70)

    print("\n[BAD APPROACH: Using if/else conditionals]")
    print("-" * 70)

    class BadCompressor:
        """Example of poorly designed compressor using conditionals."""

        def compress(self, data: str, algorithm: str, level: int = 6):
            """Compress using specified algorithm - HARD TO MAINTAIN!"""

            if algorithm == "zip":
                # ZIP compression code here
                print("Compressing with ZIP...")
                if level < 3:
                    print("  Fast compression")
                elif level < 7:
                    print("  Medium compression")
                else:
                    print("  Maximum compression")
                # ... more code

            elif algorithm == "rar":
                # RAR compression code here
                print("Compressing with RAR...")
                if level >= 7:
                    print("  Using solid archive")
                # ... more code

            elif algorithm == "7z":
                # 7-Zip compression code here
                print("Compressing with 7-Zip...")
                if level >= 7:
                    print("  Using LZMA2")
                # ... more code

            else:
                raise ValueError(f"Unknown algorithm: {algorithm}")

            # PROBLEMS:
            # 1. Long method with complex conditionals
            # 2. Hard to test individual algorithms
            # 3. Must modify class to add new algorithms (violates Open/Closed)
            # 4. All algorithm logic in one place (violates Single Responsibility)
            # 5. Difficult to reuse algorithms elsewhere

    print("\nProblems with if/else approach:")
    print("  - Violates Single Responsibility Principle")
    print("  - Violates Open/Closed Principle")
    print("  - Hard to test individual algorithms")
    print("  - Complex nested conditionals")
    print("  - Cannot reuse algorithms in other contexts")
    print("  - Difficult to maintain as more algorithms are added")

    print("\n[GOOD APPROACH: Using Strategy Pattern]")
    print("-" * 70)
    print("\nBenefits of Strategy Pattern:")
    print("  - Each algorithm in its own class (Single Responsibility)")
    print("  - Easy to add new algorithms (Open/Closed Principle)")
    print("  - Each algorithm independently testable")
    print("  - No complex conditionals")
    print("  - Algorithms reusable in other contexts")
    print("  - Clean, maintainable code")


if __name__ == "__main__":
    demonstrate_compression_strategies()
    demonstrate_runtime_selection()
    demonstrate_strategy_vs_conditionals()

    print("\n" + "=" * 70)
    print("KEY TAKEAWAYS - COMPRESSION STRATEGY PATTERN")
    print("=" * 70)
    print("""
1. Each compression algorithm is encapsulated in its own strategy class
2. Algorithms can be swapped at runtime without changing client code
3. Easy to add new compression formats without modifying existing code
4. Strategy selection can be based on multiple criteria:
   - Speed requirements
   - File type
   - File size
   - Compression ratio goals
5. Eliminates complex if/else chains
6. Each strategy can have its own configuration (compression level, etc.)
7. Promotes code reuse and testability

Real-world applications:
- File compression tools (WinRAR, 7-Zip, WinZip)
- Backup software
- Archive managers
- Database compression
- Network data compression
- Game asset packaging
    """)
