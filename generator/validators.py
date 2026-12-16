
import sqlglot
from sqlglot.errors import ParseError


def validate_sql(sql_query):
    try:
        if not sql_query or not sql_query.strip():
            return False, "Empty SQL query."

        statements = sqlglot.parse(sql_query, read="mysql")

        if not statements or any(stmt is None for stmt in statements):
            return False, "Invalid SQL query."

        if len(statements) != 1:
            return False, "Only one SQL statement is allowed."

        return True, "SQL syntax is valid."

    except (ParseError, ValueError):
        return False, "Invalid SQL syntax."
