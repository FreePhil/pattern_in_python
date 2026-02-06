"""
COMMAND PATTERN - Database Transaction System

This example demonstrates the Command pattern for database-like transactions
with full undo/redo support. Commands are used to encapsulate database
operations that can be executed, rolled back, and replayed.

Key concepts:
- Transaction logging with undo/redo
- Command history for audit trails
- Batch execution with rollback on failure
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from datetime import datetime


# ============================================================
# RECEIVER - In-Memory Database
# ============================================================

class Database:
    """Simple in-memory database that stores records in tables."""

    def __init__(self):
        self.tables: Dict[str, List[Dict]] = {}
        self.auto_ids: Dict[str, int] = {}

    def create_table(self, name: str):
        if name not in self.tables:
            self.tables[name] = []
            self.auto_ids[name] = 1
            print(f"  [DB] Created table '{name}'")

    def drop_table(self, name: str):
        if name in self.tables:
            del self.tables[name]
            del self.auto_ids[name]
            print(f"  [DB] Dropped table '{name}'")

    def insert(self, table: str, record: Dict) -> int:
        if table not in self.tables:
            raise ValueError(f"Table '{table}' does not exist")
        record_id = self.auto_ids[table]
        record["id"] = record_id
        self.tables[table].append(record.copy())
        self.auto_ids[table] += 1
        print(f"  [DB] INSERT into {table}: {record}")
        return record_id

    def delete(self, table: str, record_id: int) -> Optional[Dict]:
        if table not in self.tables:
            return None
        for i, record in enumerate(self.tables[table]):
            if record.get("id") == record_id:
                removed = self.tables[table].pop(i)
                print(f"  [DB] DELETE from {table} where id={record_id}")
                return removed
        return None

    def update(self, table: str, record_id: int, updates: Dict) -> Optional[Dict]:
        if table not in self.tables:
            return None
        for record in self.tables[table]:
            if record.get("id") == record_id:
                old_values = {k: record[k] for k in updates if k in record}
                record.update(updates)
                print(f"  [DB] UPDATE {table} SET {updates} WHERE id={record_id}")
                return old_values
        return None

    def select_all(self, table: str) -> List[Dict]:
        return self.tables.get(table, []).copy()

    def find_by_id(self, table: str, record_id: int) -> Optional[Dict]:
        for record in self.tables.get(table, []):
            if record.get("id") == record_id:
                return record.copy()
        return None

    def display(self, table: str):
        records = self.tables.get(table, [])
        print(f"\n  Table: {table} ({len(records)} records)")
        print(f"  {'-'*50}")
        for record in records:
            print(f"  {record}")


# ============================================================
# COMMAND INTERFACE
# ============================================================

class DBCommand(ABC):
    """Abstract command for database operations"""

    @abstractmethod
    def execute(self) -> bool:
        pass

    @abstractmethod
    def undo(self):
        pass

    @abstractmethod
    def get_description(self) -> str:
        pass


# ============================================================
# CONCRETE COMMANDS
# ============================================================

class CreateTableCommand(DBCommand):
    def __init__(self, db: Database, table_name: str):
        self.db = db
        self.table_name = table_name
        self.had_table = False

    def execute(self) -> bool:
        self.had_table = self.table_name in self.db.tables
        if not self.had_table:
            self.db.create_table(self.table_name)
        return True

    def undo(self):
        if not self.had_table:
            self.db.drop_table(self.table_name)

    def get_description(self):
        return f"CREATE TABLE {self.table_name}"


class InsertCommand(DBCommand):
    def __init__(self, db: Database, table: str, record: Dict):
        self.db = db
        self.table = table
        self.record = record
        self.inserted_id = None

    def execute(self) -> bool:
        try:
            self.inserted_id = self.db.insert(self.table, self.record.copy())
            return True
        except ValueError as e:
            print(f"  [ERROR] {e}")
            return False

    def undo(self):
        if self.inserted_id is not None:
            self.db.delete(self.table, self.inserted_id)

    def get_description(self):
        return f"INSERT INTO {self.table} VALUES {self.record}"


class DeleteCommand(DBCommand):
    def __init__(self, db: Database, table: str, record_id: int):
        self.db = db
        self.table = table
        self.record_id = record_id
        self.deleted_record = None

    def execute(self) -> bool:
        self.deleted_record = self.db.delete(self.table, self.record_id)
        return self.deleted_record is not None

    def undo(self):
        if self.deleted_record is not None:
            self.db.tables[self.table].append(self.deleted_record.copy())
            print(f"  [DB] RESTORED record {self.record_id} in {self.table}")

    def get_description(self):
        return f"DELETE FROM {self.table} WHERE id={self.record_id}"


class UpdateCommand(DBCommand):
    def __init__(self, db: Database, table: str, record_id: int, updates: Dict):
        self.db = db
        self.table = table
        self.record_id = record_id
        self.updates = updates
        self.old_values = None

    def execute(self) -> bool:
        self.old_values = self.db.update(self.table, self.record_id, self.updates)
        return self.old_values is not None

    def undo(self):
        if self.old_values is not None:
            self.db.update(self.table, self.record_id, self.old_values)

    def get_description(self):
        return f"UPDATE {self.table} SET {self.updates} WHERE id={self.record_id}"


# ============================================================
# INVOKER - Transaction Manager
# ============================================================

class TransactionManager:
    """
    Manages command execution with undo/redo and transaction support.
    Acts as the invoker in the Command pattern.
    """

    def __init__(self):
        self.history: List[DBCommand] = []
        self.undo_stack: List[DBCommand] = []
        self.transaction_log: List[str] = []
        self._in_transaction = False
        self._transaction_commands: List[DBCommand] = []

    def execute(self, command: DBCommand) -> bool:
        timestamp = datetime.now().strftime("%H:%M:%S")
        desc = command.get_description()
        print(f"\n[{timestamp}] Executing: {desc}")

        success = command.execute()

        if success:
            self.history.append(command)
            self.undo_stack.clear()  # Clear redo stack on new command
            self.transaction_log.append(f"[{timestamp}] {desc} - OK")

            if self._in_transaction:
                self._transaction_commands.append(command)
        else:
            self.transaction_log.append(f"[{timestamp}] {desc} - FAILED")

            if self._in_transaction:
                print("\n  [TRANSACTION] Command failed, rolling back transaction...")
                self._rollback_transaction()
                return False

        return success

    def undo(self):
        if not self.history:
            print("\n  Nothing to undo!")
            return

        command = self.history.pop()
        print(f"\n  UNDO: {command.get_description()}")
        command.undo()
        self.undo_stack.append(command)

    def redo(self):
        if not self.undo_stack:
            print("\n  Nothing to redo!")
            return

        command = self.undo_stack.pop()
        print(f"\n  REDO: {command.get_description()}")
        command.execute()
        self.history.append(command)

    def begin_transaction(self):
        print("\n" + "=" * 50)
        print("BEGIN TRANSACTION")
        print("=" * 50)
        self._in_transaction = True
        self._transaction_commands = []

    def commit_transaction(self):
        print("\n" + "=" * 50)
        print(f"COMMIT TRANSACTION ({len(self._transaction_commands)} commands)")
        print("=" * 50)
        self._in_transaction = False
        self._transaction_commands = []

    def _rollback_transaction(self):
        print(f"\n  Rolling back {len(self._transaction_commands)} commands...")
        for command in reversed(self._transaction_commands):
            print(f"  ROLLBACK: {command.get_description()}")
            command.undo()
            self.history.remove(command)
        self._transaction_commands = []
        self._in_transaction = False

    def show_history(self):
        print("\n" + "=" * 50)
        print("TRANSACTION LOG")
        print("=" * 50)
        for entry in self.transaction_log:
            print(f"  {entry}")

    def get_history_count(self):
        return len(self.history)


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("=" * 70)
    print("   Command Pattern - Database Transaction System")
    print("=" * 70)

    db = Database()
    tm = TransactionManager()

    # Example 1: Basic CRUD with undo
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Basic CRUD Operations with Undo")
    print("=" * 70)

    tm.execute(CreateTableCommand(db, "users"))
    tm.execute(InsertCommand(db, "users", {"name": "Alice", "email": "alice@example.com"}))
    tm.execute(InsertCommand(db, "users", {"name": "Bob", "email": "bob@example.com"}))
    tm.execute(InsertCommand(db, "users", {"name": "Charlie", "email": "charlie@example.com"}))

    db.display("users")

    # Update a record
    tm.execute(UpdateCommand(db, "users", 2, {"email": "bob.new@example.com"}))
    db.display("users")

    # Undo the update
    print("\n--- Undoing last operation ---")
    tm.undo()
    db.display("users")

    # Redo
    print("\n--- Redoing ---")
    tm.redo()
    db.display("users")

    # Example 2: Delete with undo
    print("\n\n" + "=" * 70)
    print("EXAMPLE 2: Delete with Undo (Restore)")
    print("=" * 70)

    tm.execute(DeleteCommand(db, "users", 3))
    db.display("users")

    print("\n--- Oops! Undo the delete ---")
    tm.undo()
    db.display("users")

    # Example 3: Transaction (all-or-nothing)
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: Transaction - All or Nothing")
    print("=" * 70)

    tm.execute(CreateTableCommand(db, "orders"))

    tm.begin_transaction()
    tm.execute(InsertCommand(db, "orders", {"user_id": 1, "product": "Laptop", "amount": 999}))
    tm.execute(InsertCommand(db, "orders", {"user_id": 2, "product": "Mouse", "amount": 29}))
    tm.commit_transaction()

    db.display("orders")

    # Example 4: Multiple undo steps
    print("\n\n" + "=" * 70)
    print("EXAMPLE 4: Multiple Undo Steps")
    print("=" * 70)

    print(f"\nHistory has {tm.get_history_count()} commands")
    print("\nUndoing 3 operations:")
    tm.undo()
    tm.undo()
    tm.undo()

    db.display("users")
    db.display("orders")

    print("\nRedoing 2 operations:")
    tm.redo()
    tm.redo()

    db.display("orders")

    # Show transaction log
    tm.show_history()

    print("\n" + "=" * 70)
    print("KEY CONCEPTS:")
    print("=" * 70)
    print("""
1. COMMAND ENCAPSULATION:
   - Each database operation is a command object
   - Commands store enough state to undo themselves

2. UNDO/REDO:
   - History stack tracks executed commands
   - Undo stack enables redo after undo
   - Each command knows how to reverse itself

3. TRANSACTIONS:
   - Group commands into atomic operations
   - If any command fails, all commands roll back
   - Ensures data consistency

4. AUDIT TRAIL:
   - Transaction log records all operations
   - Useful for debugging and compliance

5. REAL-WORLD EXAMPLES:
   - Database migration tools (Django, Alembic)
   - Text editors (undo/redo)
   - Version control systems
   - Financial transaction systems
""")
