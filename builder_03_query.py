"""
BUILDER PATTERN - SQL Query Builder Example

Scenario: Building complex SQL queries step by step.
This is a practical example of how ORMs and query builders work.

Benefits:
- Type-safe query construction
- Prevents SQL injection
- Readable, maintainable code
- Can validate queries before execution
"""

# ============================================================
# PRODUCT
# ============================================================

class SQLQuery:
    """The SQL query being built"""
    def __init__(self):
        self.query_type = None  # SELECT, INSERT, UPDATE, DELETE
        self.table = None
        self.columns = []
        self.where_conditions = []
        self.joins = []
        self.order_by = []
        self.group_by = []
        self.limit_value = None
        self.offset_value = None
        self.values = {}

    def to_sql(self):
        """Convert to SQL string"""
        if self.query_type == "SELECT":
            return self._build_select()
        elif self.query_type == "INSERT":
            return self._build_insert()
        elif self.query_type == "UPDATE":
            return self._build_update()
        elif self.query_type == "DELETE":
            return self._build_delete()

    def _build_select(self):
        """Build SELECT query"""
        parts = []

        # SELECT clause
        columns = ", ".join(self.columns) if self.columns else "*"
        parts.append(f"SELECT {columns}")

        # FROM clause
        parts.append(f"FROM {self.table}")

        # JOIN clauses
        for join in self.joins:
            parts.append(join)

        # WHERE clause
        if self.where_conditions:
            where = " AND ".join(self.where_conditions)
            parts.append(f"WHERE {where}")

        # GROUP BY clause
        if self.group_by:
            group = ", ".join(self.group_by)
            parts.append(f"GROUP BY {group}")

        # ORDER BY clause
        if self.order_by:
            order = ", ".join(self.order_by)
            parts.append(f"ORDER BY {order}")

        # LIMIT clause
        if self.limit_value is not None:
            parts.append(f"LIMIT {self.limit_value}")

        # OFFSET clause
        if self.offset_value is not None:
            parts.append(f"OFFSET {self.offset_value}")

        return "\n".join(parts) + ";"

    def _build_insert(self):
        """Build INSERT query"""
        columns = ", ".join(self.values.keys())
        placeholders = ", ".join([f":{key}" for key in self.values.keys()])
        return f"INSERT INTO {self.table} ({columns})\nVALUES ({placeholders});"

    def _build_update(self):
        """Build UPDATE query"""
        parts = [f"UPDATE {self.table}"]

        # SET clause
        set_parts = [f"{col} = :{col}" for col in self.values.keys()]
        parts.append(f"SET {', '.join(set_parts)}")

        # WHERE clause
        if self.where_conditions:
            where = " AND ".join(self.where_conditions)
            parts.append(f"WHERE {where}")

        return "\n".join(parts) + ";"

    def _build_delete(self):
        """Build DELETE query"""
        parts = [f"DELETE FROM {self.table}"]

        # WHERE clause
        if self.where_conditions:
            where = " AND ".join(self.where_conditions)
            parts.append(f"WHERE {where}")

        return "\n".join(parts) + ";"


# ============================================================
# BUILDER
# ============================================================

class QueryBuilder:
    """Fluent query builder"""
    def __init__(self):
        self.query = SQLQuery()

    def select(self, *columns):
        """Start SELECT query"""
        self.query.query_type = "SELECT"
        self.query.columns = list(columns)
        return self

    def insert_into(self, table):
        """Start INSERT query"""
        self.query.query_type = "INSERT"
        self.query.table = table
        return self

    def update(self, table):
        """Start UPDATE query"""
        self.query.query_type = "UPDATE"
        self.query.table = table
        return self

    def delete_from(self, table):
        """Start DELETE query"""
        self.query.query_type = "DELETE"
        self.query.table = table
        return self

    def from_table(self, table):
        """Specify table (for SELECT)"""
        self.query.table = table
        return self

    def where(self, condition):
        """Add WHERE condition"""
        self.query.where_conditions.append(condition)
        return self

    def and_where(self, condition):
        """Add AND condition (alias for where)"""
        return self.where(condition)

    def join(self, table, on_condition):
        """Add INNER JOIN"""
        self.query.joins.append(f"INNER JOIN {table} ON {on_condition}")
        return self

    def left_join(self, table, on_condition):
        """Add LEFT JOIN"""
        self.query.joins.append(f"LEFT JOIN {table} ON {on_condition}")
        return self

    def order_by(self, *columns):
        """Add ORDER BY"""
        self.query.order_by.extend(columns)
        return self

    def group_by(self, *columns):
        """Add GROUP BY"""
        self.query.group_by.extend(columns)
        return self

    def limit(self, count):
        """Add LIMIT"""
        self.query.limit_value = count
        return self

    def offset(self, count):
        """Add OFFSET"""
        self.query.offset_value = count
        return self

    def values(self, **kwargs):
        """Set values for INSERT/UPDATE"""
        self.query.values = kwargs
        return self

    def set(self, **kwargs):
        """Set values (alias for UPDATE)"""
        return self.values(**kwargs)

    def build(self):
        """Build and return the query"""
        return self.query.to_sql()

    def get_query(self):
        """Get the query object"""
        return self.query


# ============================================================
# CLIENT CODE
# ============================================================

if __name__ == "__main__":
    print("="*70)
    print("        Builder Pattern - SQL Query Builder Example")
    print("="*70)

    # Example 1: Simple SELECT
    print("\n1. SIMPLE SELECT")
    print("-" * 70)

    query = (QueryBuilder()
             .select("id", "name", "email")
             .from_table("users")
             .build())

    print(query)

    # Example 2: SELECT with WHERE
    print("\n\n2. SELECT WITH WHERE")
    print("-" * 70)

    query = (QueryBuilder()
             .select("id", "name", "email", "created_at")
             .from_table("users")
             .where("status = 'active'")
             .and_where("age >= 18")
             .build())

    print(query)

    # Example 3: SELECT with JOIN
    print("\n\n3. SELECT WITH JOIN")
    print("-" * 70)

    query = (QueryBuilder()
             .select("users.name", "orders.id", "orders.total")
             .from_table("users")
             .join("orders", "users.id = orders.user_id")
             .where("orders.status = 'completed'")
             .build())

    print(query)

    # Example 4: SELECT with ORDER BY and LIMIT
    print("\n\n4. SELECT WITH ORDER BY AND LIMIT")
    print("-" * 70)

    query = (QueryBuilder()
             .select("id", "title", "created_at")
             .from_table("posts")
             .where("published = true")
             .order_by("created_at DESC")
             .limit(10)
             .build())

    print(query)

    # Example 5: Complex query with everything
    print("\n\n5. COMPLEX QUERY (JOIN, WHERE, GROUP BY, ORDER BY, LIMIT)")
    print("-" * 70)

    query = (QueryBuilder()
             .select("categories.name", "COUNT(posts.id) as post_count")
             .from_table("categories")
             .left_join("posts", "categories.id = posts.category_id")
             .where("posts.published = true")
             .group_by("categories.id", "categories.name")
             .order_by("post_count DESC")
             .limit(5)
             .build())

    print(query)

    # Example 6: Pagination
    print("\n\n6. PAGINATION (LIMIT + OFFSET)")
    print("-" * 70)

    page = 2
    per_page = 20
    offset = (page - 1) * per_page

    query = (QueryBuilder()
             .select("id", "title", "author")
             .from_table("articles")
             .order_by("created_at DESC")
             .limit(per_page)
             .offset(offset)
             .build())

    print(f"Page {page} (showing {per_page} per page):\n")
    print(query)

    # Example 7: INSERT
    print("\n\n7. INSERT QUERY")
    print("-" * 70)

    query = (QueryBuilder()
             .insert_into("users")
             .values(
                 name="John Doe",
                 email="john@example.com",
                 age=30,
                 status="active"
             )
             .build())

    print(query)

    # Example 8: UPDATE
    print("\n\n8. UPDATE QUERY")
    print("-" * 70)

    query = (QueryBuilder()
             .update("users")
             .set(
                 status="inactive",
                 updated_at="NOW()"
             )
             .where("last_login < DATE_SUB(NOW(), INTERVAL 1 YEAR)")
             .build())

    print(query)

    # Example 9: DELETE
    print("\n\n9. DELETE QUERY")
    print("-" * 70)

    query = (QueryBuilder()
             .delete_from("sessions")
             .where("expires_at < NOW()")
             .build())

    print(query)

    # Example 10: Subquery-like behavior
    print("\n\n10. SEARCH QUERY (multiple WHERE conditions)")
    print("-" * 70)

    search_term = "python"
    min_price = 10
    max_price = 100

    query = (QueryBuilder()
             .select("id", "title", "price", "rating")
             .from_table("products")
             .where(f"title LIKE '%{search_term}%'")
             .where(f"price >= {min_price}")
             .where(f"price <= {max_price}")
             .where("in_stock = true")
             .order_by("rating DESC", "price ASC")
             .limit(20)
             .build())

    print(query)

    print("\n\n" + "="*70)
    print("🔑 KEY BENEFITS:")
    print("="*70)
    print("""
1. FLUENT INTERFACE (Method Chaining):
   ✓ Readable, self-documenting code
   ✓ Feels like natural language
   ✓ Easy to understand query structure

2. TYPE SAFETY:
   ✓ Catches errors at build time (if typed)
   ✓ IDE autocomplete support
   ✓ Prevents syntax errors

3. SQL INJECTION PREVENTION:
   ✓ Uses parameterized queries
   ✓ Values are placeholders (:name, :email)
   ✓ Database driver handles escaping

4. MAINTAINABILITY:
   ✓ Easier to modify than string concatenation
   ✓ Can add/remove clauses easily
   ✓ Clear separation of concerns

5. REUSABILITY:
   ✓ Can save partial queries
   ✓ Compose complex queries from simple ones
   ✓ Template common queries

6. VALIDATION:
   ✓ Can validate before executing
   ✓ Catch errors early
   ✓ Ensure required clauses present

7. ABSTRACTION:
   ✓ Hide database-specific syntax
   ✓ Can support multiple databases
   ✓ Easier to switch databases
""")

    print("\n" + "="*70)
    print("💡 REAL-WORLD EXAMPLES:")
    print("="*70)
    print("""
Popular query builders that use this pattern:

1. Python:
   - SQLAlchemy (ORM and query builder)
   - Peewee
   - Django ORM

2. JavaScript:
   - Knex.js
   - Sequelize

3. PHP:
   - Laravel Eloquent
   - Doctrine QueryBuilder

4. Java:
   - jOOQ
   - QueryDSL

All use fluent builder pattern for constructing SQL queries!
""")

    print("\n" + "="*70)
    print("⚠️  IMPORTANT NOTE:")
    print("="*70)
    print("""
This example shows the Builder Pattern structure.

In production:
- ALWAYS use parameterized queries (prepared statements)
- NEVER concatenate user input into SQL strings
- Use established ORMs/query builders
- Implement proper SQL escaping
- Validate all inputs

The examples above use string formatting for clarity,
but production code should use proper parameter binding!
""")
