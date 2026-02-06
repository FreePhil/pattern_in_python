"""
Singleton Pattern - Exercise: Database Connection Pool
=======================================================

EXERCISE: Implement a thread-safe Database Connection Pool singleton.

A connection pool manages database connections to improve performance by:
- Reusing connections instead of creating new ones
- Limiting the number of concurrent connections
- Managing connection lifecycle (acquire, release, cleanup)

YOUR TASK:
Implement the DatabaseConnectionPool class with the following features:

1. Singleton pattern with thread safety
2. Pool of reusable database connections
3. acquire() method to get a connection from the pool
4. release() method to return a connection to the pool
5. Maximum pool size limit
6. Connection timeout handling
7. Proper cleanup of unused connections
8. Statistics (total connections, active connections, available connections)

REQUIREMENTS:
- Must be thread-safe
- Must block when pool is exhausted (no more available connections)
- Must implement proper resource cleanup
- Should handle connection errors gracefully

BONUS CHALLENGES:
- Add connection health checking
- Implement connection recycling after max usage
- Add connection idle timeout
- Create connection retry logic with exponential backoff
"""

import threading
import time
import random
from typing import Optional, List
from contextlib import contextmanager


# Mock Database Connection (simulates a real database connection)
class DatabaseConnection:
    """
    Mock database connection for demonstration purposes.
    In real scenarios, this would be a connection to PostgreSQL, MySQL, etc.
    """

    _connection_counter = 0
    _counter_lock = threading.Lock()

    def __init__(self):
        with DatabaseConnection._counter_lock:
            DatabaseConnection._connection_counter += 1
            self.connection_id = DatabaseConnection._connection_counter

        self.created_at = time.time()
        self.last_used = self.created_at
        self.usage_count = 0
        self.is_open = True

    def execute(self, query: str) -> str:
        """
        Execute a database query (mock implementation).

        Args:
            query: SQL query to execute

        Returns:
            Query result as string
        """
        if not self.is_open:
            raise Exception("Connection is closed")

        self.last_used = time.time()
        self.usage_count += 1

        # Simulate query execution time
        time.sleep(random.uniform(0.01, 0.05))

        return f"[Connection {self.connection_id}] Executed: {query}"

    def close(self):
        """Close the database connection."""
        self.is_open = False

    def is_healthy(self) -> bool:
        """Check if connection is healthy."""
        return self.is_open

    def __repr__(self):
        return f"Connection(id={self.connection_id}, usage={self.usage_count})"


# TODO: Implement DatabaseConnectionPool as a Singleton
class DatabaseConnectionPool:
    """
    Thread-safe Singleton Database Connection Pool.

    TODO: Implement the following methods:
    - __new__: Singleton pattern implementation
    - __init__: Initialize the pool
    - acquire: Get a connection from the pool
    - release: Return a connection to the pool
    - get_stats: Return pool statistics
    - close_all: Close all connections and cleanup
    """

    # TODO: Add class variables for singleton pattern
    _instance: Optional['DatabaseConnectionPool'] = None
    _lock: threading.Lock = threading.Lock()
    _initialized: bool = False

    def __new__(cls, max_size: int = 5):
        """
        TODO: Implement singleton pattern with thread safety.

        Hint: Use double-checked locking pattern
        """
        # TODO: Your implementation here
        pass

    def __init__(self, max_size: int = 5):
        """
        Initialize the connection pool.

        TODO: Initialize the following:
        - Maximum pool size
        - Available connections list
        - Active connections set
        - Synchronization primitives (locks, semaphores)

        Args:
            max_size: Maximum number of connections in the pool
        """
        # TODO: Your implementation here
        pass

    def acquire(self, timeout: Optional[float] = None) -> DatabaseConnection:
        """
        Acquire a connection from the pool.

        TODO: Implement connection acquisition logic:
        - Try to get a connection from available pool
        - If pool is empty but not at max size, create new connection
        - If pool is exhausted, wait for a connection to be released
        - Handle timeout if specified

        Args:
            timeout: Maximum time to wait for a connection (None = wait forever)

        Returns:
            Database connection

        Raises:
            TimeoutError: If timeout is reached
        """
        # TODO: Your implementation here
        pass

    def release(self, connection: DatabaseConnection):
        """
        Release a connection back to the pool.

        TODO: Implement connection release logic:
        - Validate the connection
        - Check connection health
        - Return to available pool if healthy
        - Close and discard if unhealthy

        Args:
            connection: Database connection to release
        """
        # TODO: Your implementation here
        pass

    @contextmanager
    def connection(self, timeout: Optional[float] = None):
        """
        Context manager for automatic connection acquisition and release.

        TODO: Implement context manager:
        - Acquire connection on enter
        - Release connection on exit (even if exception occurs)

        Usage:
            with pool.connection() as conn:
                conn.execute("SELECT * FROM users")

        Args:
            timeout: Maximum time to wait for a connection

        Yields:
            Database connection
        """
        # TODO: Your implementation here
        pass

    def get_stats(self) -> dict:
        """
        Get pool statistics.

        TODO: Return dictionary with:
        - total_connections: Total connections created
        - active_connections: Currently in use
        - available_connections: Ready to use
        - max_size: Maximum pool size

        Returns:
            Dictionary with pool statistics
        """
        # TODO: Your implementation here
        pass

    def close_all(self):
        """
        Close all connections and cleanup the pool.

        TODO: Implement cleanup:
        - Close all available connections
        - Close all active connections
        - Clear all data structures
        """
        # TODO: Your implementation here
        pass


# SOLUTION (Uncomment to see the solution)
"""
class DatabaseConnectionPool:
    '''Thread-safe Singleton Database Connection Pool.'''

    _instance: Optional['DatabaseConnectionPool'] = None
    _lock: threading.Lock = threading.Lock()
    _initialized: bool = False

    def __new__(cls, max_size: int = 5):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self, max_size: int = 5):
        if not DatabaseConnectionPool._initialized:
            with DatabaseConnectionPool._lock:
                if not DatabaseConnectionPool._initialized:
                    self.max_size = max_size
                    self._available: List[DatabaseConnection] = []
                    self._active: set = set()
                    self._pool_lock = threading.RLock()
                    self._semaphore = threading.Semaphore(max_size)
                    DatabaseConnectionPool._initialized = True

    def _create_connection(self) -> DatabaseConnection:
        '''Create a new database connection.'''
        return DatabaseConnection()

    def acquire(self, timeout: Optional[float] = None) -> DatabaseConnection:
        '''Acquire a connection from the pool.'''
        # Wait for a slot to be available
        if not self._semaphore.acquire(timeout=timeout):
            raise TimeoutError("Timeout waiting for database connection")

        with self._pool_lock:
            # Try to reuse an existing connection
            if self._available:
                connection = self._available.pop()
            else:
                # Create a new connection
                connection = self._create_connection()

            # Move to active set
            self._active.add(connection)
            return connection

    def release(self, connection: DatabaseConnection):
        '''Release a connection back to the pool.'''
        with self._pool_lock:
            if connection not in self._active:
                raise ValueError("Connection is not from this pool")

            # Remove from active set
            self._active.remove(connection)

            # Check if connection is still healthy
            if connection.is_healthy():
                # Return to available pool
                self._available.append(connection)
            else:
                # Close unhealthy connection
                connection.close()

            # Release semaphore slot
            self._semaphore.release()

    @contextmanager
    def connection(self, timeout: Optional[float] = None):
        '''Context manager for automatic connection management.'''
        conn = self.acquire(timeout=timeout)
        try:
            yield conn
        finally:
            self.release(conn)

    def get_stats(self) -> dict:
        '''Get pool statistics.'''
        with self._pool_lock:
            return {
                'total_connections': len(self._available) + len(self._active),
                'active_connections': len(self._active),
                'available_connections': len(self._available),
                'max_size': self.max_size
            }

    def close_all(self):
        '''Close all connections and cleanup.'''
        with self._pool_lock:
            # Close all available connections
            for conn in self._available:
                conn.close()
            self._available.clear()

            # Close all active connections
            for conn in self._active:
                conn.close()
            self._active.clear()
"""


def test_connection_pool():
    """
    Test the DatabaseConnectionPool implementation.

    This function will test:
    - Singleton behavior
    - Connection acquisition and release
    - Pool size limits
    - Thread safety
    - Context manager usage
    """
    print("=" * 70)
    print("DATABASE CONNECTION POOL TEST")
    print("=" * 70)

    # Test 1: Singleton behavior
    print("\n1. Testing Singleton Behavior:")
    print("-" * 50)
    pool1 = DatabaseConnectionPool(max_size=3)
    pool2 = DatabaseConnectionPool(max_size=10)  # max_size should be ignored
    print(f"pool1 is pool2: {pool1 is pool2}")
    print(f"Expected: True (same instance)")

    # Test 2: Basic connection acquisition
    print("\n2. Testing Basic Connection Acquisition:")
    print("-" * 50)
    try:
        conn1 = pool1.acquire()
        print(f"Acquired connection: {conn1}")
        result = conn1.execute("SELECT * FROM users")
        print(f"Query result: {result}")
        pool1.release(conn1)
        print("Connection released successfully")
    except Exception as e:
        print(f"Error: {e}")

    # Test 3: Context manager
    print("\n3. Testing Context Manager:")
    print("-" * 50)
    try:
        with pool1.connection() as conn:
            print(f"Using connection: {conn}")
            result = conn.execute("INSERT INTO users VALUES (1, 'Alice')")
            print(f"Query result: {result}")
        print("Connection automatically released")
    except Exception as e:
        print(f"Error: {e}")

    # Test 4: Pool statistics
    print("\n4. Testing Pool Statistics:")
    print("-" * 50)
    try:
        stats = pool1.get_stats()
        print(f"Pool stats: {stats}")
    except Exception as e:
        print(f"Error: {e}")

    # Test 5: Pool size limit
    print("\n5. Testing Pool Size Limit:")
    print("-" * 50)
    try:
        connections = []
        for i in range(pool1.max_size):
            conn = pool1.acquire()
            connections.append(conn)
            print(f"Acquired connection {i + 1}/{pool1.max_size}: {conn}")

        stats = pool1.get_stats()
        print(f"Pool stats (all acquired): {stats}")

        # Try to acquire one more (should timeout)
        print("\nTrying to acquire one more connection (should timeout)...")
        try:
            conn = pool1.acquire(timeout=1.0)
            print(f"ERROR: Should have timed out! Got: {conn}")
        except TimeoutError:
            print("SUCCESS: Correctly timed out when pool exhausted")

        # Release all connections
        print("\nReleasing all connections...")
        for conn in connections:
            pool1.release(conn)
        print("All connections released")

        stats = pool1.get_stats()
        print(f"Pool stats (after release): {stats}")

    except Exception as e:
        print(f"Error: {e}")


def test_multithreaded_pool():
    """
    Test connection pool with multiple threads.
    """
    print("\n" + "=" * 70)
    print("MULTITHREADED CONNECTION POOL TEST")
    print("=" * 70)

    pool = DatabaseConnectionPool(max_size=5)
    results = []
    results_lock = threading.Lock()

    def worker(worker_id: int, num_queries: int):
        """Worker function that executes queries."""
        try:
            for i in range(num_queries):
                with pool.connection(timeout=5.0) as conn:
                    query = f"SELECT * FROM table WHERE worker_id = {worker_id}"
                    result = conn.execute(query)

                    with results_lock:
                        results.append({
                            'worker_id': worker_id,
                            'query_num': i + 1,
                            'result': result
                        })

                # Simulate some processing time
                time.sleep(random.uniform(0.01, 0.05))

        except Exception as e:
            print(f"Worker {worker_id} error: {e}")

    # Create threads
    threads = []
    num_workers = 10
    queries_per_worker = 5

    print(f"\nStarting {num_workers} workers, each executing {queries_per_worker} queries...")
    print(f"Pool size: {pool.max_size}")

    start_time = time.time()

    for i in range(num_workers):
        thread = threading.Thread(
            target=worker,
            args=(i + 1, queries_per_worker),
            name=f"Worker-{i + 1}"
        )
        threads.append(thread)
        thread.start()

    # Wait for all threads
    for thread in threads:
        thread.join()

    end_time = time.time()
    elapsed_time = end_time - start_time

    # Display results
    print(f"\n" + "-" * 50)
    print(f"Total queries executed: {len(results)}")
    print(f"Expected queries: {num_workers * queries_per_worker}")
    print(f"Time elapsed: {elapsed_time:.2f} seconds")
    print(f"Queries per second: {len(results) / elapsed_time:.2f}")

    final_stats = pool.get_stats()
    print(f"\nFinal pool stats: {final_stats}")

    if len(results) == num_workers * queries_per_worker:
        print("\nSUCCESS: All queries completed successfully!")
    else:
        print("\nERROR: Some queries failed!")


def demonstrate_best_practices():
    """
    Demonstrate best practices for using connection pools.
    """
    print("\n" + "=" * 70)
    print("CONNECTION POOL BEST PRACTICES")
    print("=" * 70)

    pool = DatabaseConnectionPool(max_size=3)

    print("\n1. Always use context manager (automatic cleanup):")
    print("-" * 50)
    with pool.connection() as conn:
        result = conn.execute("SELECT COUNT(*) FROM users")
        print(f"Result: {result}")
    print("Connection automatically released!")

    print("\n2. Handle errors properly:")
    print("-" * 50)
    try:
        with pool.connection(timeout=2.0) as conn:
            result = conn.execute("SELECT * FROM products")
            print(f"Result: {result}")
            # Even if error occurs here, connection is released
            # raise Exception("Simulated error")
    except Exception as e:
        print(f"Error handled: {e}")
    print("Connection still released properly!")

    print("\n3. Monitor pool statistics:")
    print("-" * 50)
    stats = pool.get_stats()
    print(f"Current stats: {stats}")
    print("Use these to monitor pool health and adjust size if needed")

    print("\n4. Clean up when done:")
    print("-" * 50)
    pool.close_all()
    print("All connections closed and pool cleaned up")


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("EXERCISE: DATABASE CONNECTION POOL")
    print("=" * 70)
    print("\nIMPORTANT: The solution is commented out in the code.")
    print("Try implementing the DatabaseConnectionPool class yourself first!")
    print("Then uncomment the SOLUTION section to compare your implementation.")
    print("=" * 70)

    # Uncomment these tests after implementing the class
    # test_connection_pool()
    # test_multithreaded_pool()
    # demonstrate_best_practices()

    print("\n" + "=" * 70)
    print("Uncomment the test functions to run them after implementing the class!")
    print("=" * 70)
