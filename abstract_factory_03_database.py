"""
ABSTRACT FACTORY PATTERN - Database Connector Example

This example shows how Abstract Factory can create families of database components
(Connection, Query, Transaction) for different database systems (MySQL, PostgreSQL, MongoDB).

Real-world: An application that needs to support multiple databases. Each database
family provides compatible connection, query builder, and transaction objects.
"""

# ============================================================
# ABSTRACT PRODUCTS
# ============================================================

class Connection:
    """Abstract product - Database connection interface"""
    def connect(self):
        raise NotImplementedError()

    def disconnect(self):
        raise NotImplementedError()

    def get_info(self):
        raise NotImplementedError()


class QueryBuilder:
    """Abstract product - Query builder interface"""
    def select(self, table, columns):
        raise NotImplementedError()

    def insert(self, table, data):
        raise NotImplementedError()

    def get_syntax(self):
        raise NotImplementedError()


class Transaction:
    """Abstract product - Transaction interface"""
    def begin(self):
        raise NotImplementedError()

    def commit(self):
        raise NotImplementedError()

    def rollback(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE PRODUCTS - MYSQL FAMILY
# ============================================================

class MySQLConnection(Connection):
    """MySQL database connection"""
    def connect(self):
        return "Connected to MySQL database on port 3306"

    def disconnect(self):
        return "Disconnected from MySQL"

    def get_info(self):
        return "MySQL 8.0.32 (Relational Database)"


class MySQLQueryBuilder(QueryBuilder):
    """MySQL query builder with MySQL-specific syntax"""
    def select(self, table, columns):
        cols = ", ".join(columns)
        return f"SELECT {cols} FROM {table};"

    def insert(self, table, data):
        columns = ", ".join(data.keys())
        values = ", ".join(f"'{v}'" for v in data.values())
        return f"INSERT INTO {table} ({columns}) VALUES ({values});"

    def get_syntax(self):
        return "MySQL syntax (backticks for identifiers, LIMIT clause)"


class MySQLTransaction(Transaction):
    """MySQL transaction handler"""
    def begin(self):
        return "START TRANSACTION; (MySQL)"

    def commit(self):
        return "COMMIT; (MySQL)"

    def rollback(self):
        return "ROLLBACK; (MySQL)"


# ============================================================
# CONCRETE PRODUCTS - POSTGRESQL FAMILY
# ============================================================

class PostgreSQLConnection(Connection):
    """PostgreSQL database connection"""
    def connect(self):
        return "Connected to PostgreSQL database on port 5432"

    def disconnect(self):
        return "Disconnected from PostgreSQL"

    def get_info(self):
        return "PostgreSQL 15.2 (Advanced Relational Database)"


class PostgreSQLQueryBuilder(QueryBuilder):
    """PostgreSQL query builder with PostgreSQL-specific syntax"""
    def select(self, table, columns):
        cols = ", ".join(columns)
        return f"SELECT {cols} FROM {table};"

    def insert(self, table, data):
        columns = ", ".join(data.keys())
        values = ", ".join(f"'{v}'" for v in data.values())
        return f"INSERT INTO {table} ({columns}) VALUES ({values}) RETURNING id;"

    def get_syntax(self):
        return "PostgreSQL syntax (double quotes for identifiers, RETURNING clause)"


class PostgreSQLTransaction(Transaction):
    """PostgreSQL transaction handler"""
    def begin(self):
        return "BEGIN; (PostgreSQL)"

    def commit(self):
        return "COMMIT; (PostgreSQL)"

    def rollback(self):
        return "ROLLBACK; (PostgreSQL)"


# ============================================================
# CONCRETE PRODUCTS - MONGODB FAMILY
# ============================================================

class MongoDBConnection(Connection):
    """MongoDB database connection"""
    def connect(self):
        return "Connected to MongoDB cluster on port 27017"

    def disconnect(self):
        return "Disconnected from MongoDB"

    def get_info(self):
        return "MongoDB 6.0.5 (NoSQL Document Database)"


class MongoDBQueryBuilder(QueryBuilder):
    """MongoDB query builder with MongoDB-specific syntax"""
    def select(self, collection, fields):
        fields_dict = {f: 1 for f in fields}
        return f"db.{collection}.find({{}}, {fields_dict})"

    def insert(self, collection, data):
        return f"db.{collection}.insertOne({data})"

    def get_syntax(self):
        return "MongoDB syntax (JSON documents, collection methods)"


class MongoDBTransaction(Transaction):
    """MongoDB transaction handler (session-based)"""
    def begin(self):
        return "session.startTransaction(); (MongoDB)"

    def commit(self):
        return "session.commitTransaction(); (MongoDB)"

    def rollback(self):
        return "session.abortTransaction(); (MongoDB)"


# ============================================================
# ABSTRACT FACTORY
# ============================================================

class DatabaseFactory:
    """Abstract factory for creating database component families"""
    def create_connection(self) -> Connection:
        raise NotImplementedError()

    def create_query_builder(self) -> QueryBuilder:
        raise NotImplementedError()

    def create_transaction(self) -> Transaction:
        raise NotImplementedError()

    def get_database_type(self):
        raise NotImplementedError()


# ============================================================
# CONCRETE FACTORIES
# ============================================================

class MySQLFactory(DatabaseFactory):
    """Factory for creating MySQL component family"""
    def create_connection(self) -> Connection:
        return MySQLConnection()

    def create_query_builder(self) -> QueryBuilder:
        return MySQLQueryBuilder()

    def create_transaction(self) -> Transaction:
        return MySQLTransaction()

    def get_database_type(self):
        return "MySQL (Relational)"


class PostgreSQLFactory(DatabaseFactory):
    """Factory for creating PostgreSQL component family"""
    def create_connection(self) -> Connection:
        return PostgreSQLConnection()

    def create_query_builder(self) -> QueryBuilder:
        return PostgreSQLQueryBuilder()

    def create_transaction(self) -> Transaction:
        return PostgreSQLTransaction()

    def get_database_type(self):
        return "PostgreSQL (Relational)"


class MongoDBFactory(DatabaseFactory):
    """Factory for creating MongoDB component family"""
    def create_connection(self) -> Connection:
        return MongoDBConnection()

    def create_query_builder(self) -> QueryBuilder:
        return MongoDBQueryBuilder()

    def create_transaction(self) -> Transaction:
        return MongoDBTransaction()

    def get_database_type(self):
        return "MongoDB (NoSQL)"


# ============================================================
# CLIENT CODE
# ============================================================

class DatabaseClient:
    """Client that works with any database through abstract interface"""
    def __init__(self, factory: DatabaseFactory):
        self.factory = factory
        self.connection = None
        self.query_builder = None
        self.transaction = None
        self.db_type = factory.get_database_type()

    def initialize(self):
        """Initialize database components"""
        self.connection = self.factory.create_connection()
        self.query_builder = self.factory.create_query_builder()
        self.transaction = self.factory.create_transaction()

    def execute_workflow(self):
        """Execute a typical database workflow"""
        print(f"\nDatabase: {self.db_type}")
        print("="*60)

        # Connect
        print(f"1. {self.connection.connect()}")
        print(f"   {self.connection.get_info()}")

        # Build queries
        print(f"\n2. Query Syntax: {self.query_builder.get_syntax()}")

        select_query = self.query_builder.select(
            "users",
            ["id", "name", "email"]
        )
        print(f"   SELECT: {select_query}")

        insert_query = self.query_builder.insert(
            "users",
            {"name": "John", "email": "john@example.com"}
        )
        print(f"   INSERT: {insert_query}")

        # Transaction
        print(f"\n3. Transaction:")
        print(f"   {self.transaction.begin()}")
        print(f"   Executing queries...")
        print(f"   {self.transaction.commit()}")

        # Disconnect
        print(f"\n4. {self.connection.disconnect()}")


class Application:
    """Application that can work with different databases"""
    def __init__(self, db_factory: DatabaseFactory):
        self.db_client = DatabaseClient(db_factory)

    def run(self):
        """Run the application"""
        self.db_client.initialize()
        self.db_client.execute_workflow()


# ============================================================
# CONFIGURATION
# ============================================================

class DatabaseConfig:
    """Configuration system for database selection"""
    DATABASES = {
        "mysql": MySQLFactory,
        "postgresql": PostgreSQLFactory,
        "postgres": PostgreSQLFactory,  # Alias
        "mongodb": MongoDBFactory,
        "mongo": MongoDBFactory  # Alias
    }

    @classmethod
    def get_factory(cls, db_type: str) -> DatabaseFactory:
        """Get database factory based on configuration"""
        db_type_lower = db_type.lower()
        if db_type_lower not in cls.DATABASES:
            raise ValueError(f"Unknown database type: {db_type}")
        return cls.DATABASES[db_type_lower]()

    @classmethod
    def get_available_databases(cls):
        """List available database types"""
        return list(set(cls.DATABASES.keys()))


# ============================================================
# DEMO
# ============================================================

if __name__ == "__main__":
    print("="*70)
    print("   Abstract Factory Pattern - Database Connector Example")
    print("="*70)

    # Example 1: Use different databases
    print("\n" + "="*70)
    print("EXAMPLE 1: Different Database Families")
    print("="*70)

    # MySQL
    mysql_app = Application(MySQLFactory())
    mysql_app.run()

    # PostgreSQL
    postgres_app = Application(PostgreSQLFactory())
    postgres_app.run()

    # MongoDB
    mongo_app = Application(MongoDBFactory())
    mongo_app.run()

    # Example 2: Configuration-based database selection
    print("\n\n" + "="*70)
    print("EXAMPLE 2: Configuration-Based Selection")
    print("="*70)

    print(f"Available databases: {', '.join(DatabaseConfig.get_available_databases())}")

    # Simulate configuration file
    configs = ["mysql", "postgres", "mongodb"]

    for config in configs:
        print(f"\nConfiguration: DATABASE_TYPE={config}")
        factory = DatabaseConfig.get_factory(config)
        app = Application(factory)
        app.run()

    # Example 3: Comparing database syntax
    print("\n\n" + "="*70)
    print("EXAMPLE 3: Database Syntax Comparison")
    print("="*70)

    factories = [
        ("MySQL", MySQLFactory()),
        ("PostgreSQL", PostgreSQLFactory()),
        ("MongoDB", MongoDBFactory())
    ]

    data = {"name": "Alice", "age": "30"}

    for db_name, factory in factories:
        qb = factory.create_query_builder()
        print(f"\n{db_name}:")
        print(f"  SELECT: {qb.select('users', ['name', 'age'])}")
        print(f"  INSERT: {qb.insert('users', data)}")

    # Example 4: Transaction handling
    print("\n\n" + "="*70)
    print("EXAMPLE 4: Transaction Handling")
    print("="*70)

    def perform_transaction(factory: DatabaseFactory, operations: list):
        """Perform a series of database operations in a transaction"""
        db_type = factory.get_database_type()
        trans = factory.create_transaction()

        print(f"\n{db_type} Transaction:")
        print(f"  {trans.begin()}")

        for i, op in enumerate(operations, 1):
            print(f"  Operation {i}: {op}")

        if "error" in operations:
            print(f"  Error detected!")
            print(f"  {trans.rollback()}")
        else:
            print(f"  All operations successful")
            print(f"  {trans.commit()}")

    operations_success = ["INSERT user", "UPDATE profile", "DELETE cache"]
    operations_fail = ["INSERT user", "UPDATE profile", "error", "DELETE cache"]

    perform_transaction(MySQLFactory(), operations_success)
    perform_transaction(PostgreSQLFactory(), operations_fail)

    # Example 5: Database migration simulation
    print("\n\n" + "="*70)
    print("EXAMPLE 5: Database Migration (MySQL to PostgreSQL)")
    print("="*70)

    print("\nStep 1: Export from MySQL")
    mysql_factory = MySQLFactory()
    mysql_conn = mysql_factory.create_connection()
    mysql_qb = mysql_factory.create_query_builder()
    print(f"  {mysql_conn.connect()}")
    print(f"  {mysql_qb.select('users', ['*'])}")
    print(f"  Exporting data...")
    print(f"  {mysql_conn.disconnect()}")

    print("\nStep 2: Import to PostgreSQL")
    postgres_factory = PostgreSQLFactory()
    postgres_conn = postgres_factory.create_connection()
    postgres_qb = postgres_factory.create_query_builder()
    print(f"  {postgres_conn.connect()}")
    print(f"  {postgres_qb.insert('users', {'name': 'John', 'email': 'john@example.com'})}")
    print(f"  Importing data...")
    print(f"  {postgres_conn.disconnect()}")

    print("\nStep 3: Switch application to use PostgreSQL")
    print("  Change: factory = MySQLFactory()")
    print("  To:     factory = PostgreSQLFactory()")
    print("  All database operations now use PostgreSQL!")

    print("\n\n" + "="*70)
    print("KEY CONCEPTS:")
    print("="*70)
    print("""
1. DATABASE FAMILIES:
   - MySQL Family: Connection, QueryBuilder, Transaction (MySQL-specific)
   - PostgreSQL Family: Connection, QueryBuilder, Transaction (PostgreSQL-specific)
   - MongoDB Family: Connection, QueryBuilder, Transaction (MongoDB-specific)
   - All components in a family are compatible

2. CONSISTENCY GUARANTEE:
   - Can't mix MySQL connection with MongoDB query builder
   - All components speak the same "database language"
   - Type safety ensures correctness

3. DATABASE PORTABILITY:
   - Application code doesn't depend on specific database
   - Easy to switch databases (change one line)
   - Support multiple databases simultaneously

4. REAL-WORLD USE CASES:
   - Multi-tenant apps (different customers use different DBs)
   - Testing (use SQLite for tests, PostgreSQL for production)
   - Cloud migration (migrate from one DB to another)
   - Database abstraction layers (like SQLAlchemy, Hibernate)

5. BENEFITS:
   - Isolate database-specific code
   - Easy database switching
   - Support multiple databases
   - Testability (mock database factory)

6. WHEN TO USE:
   - Application needs to support multiple databases
   - Database choice determined at runtime/configuration
   - Need to isolate database-specific code
   - Planning potential database migration

7. SYNTAX DIFFERENCES HANDLED:
   - MySQL: LIMIT, backticks, AUTO_INCREMENT
   - PostgreSQL: OFFSET/LIMIT, RETURNING, SERIAL
   - MongoDB: JSON documents, collection methods
   - Factory creates appropriate components for each
""")

    print("\n" + "="*70)
    print("REAL-WORLD EXAMPLE:")
    print("="*70)
    print("""
Configuration file (config.yaml):
  database:
    type: postgresql  # or mysql, mongodb
    host: localhost
    port: 5432

Application startup:
  db_type = config.get('database.type')
  factory = DatabaseConfig.get_factory(db_type)
  app = Application(factory)
  app.run()

Result:
  - All database operations use PostgreSQL components
  - Change config to 'mysql' - everything switches automatically
  - No code changes required!
""")
