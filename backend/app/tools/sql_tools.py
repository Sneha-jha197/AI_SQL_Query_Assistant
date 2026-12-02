# list_tables	  -- Calls LangChain to discover tables
# get_table_schema -- Retrieves schema and sample records
# execute_sql	-- Runs SQL using a read-only SQLite connection
import sqlite3
import re

from langchain_core.tools import tool
from langchain_community.utilities import SQLDatabase

from app.database.connection import engine, DATABASE_PATH


# Connect LangChain with the existing database
db = SQLDatabase(engine)


@tool
def list_tables() -> str:
    """List all available tables in the database."""

    tables = db.get_usable_table_names()

    return ", ".join(tables)


@tool
def get_table_schema(table_names: str) -> str:
    """
    Get the schema and sample rows of specified tables.
    Provide table names as a comma-separated string.
    """

    try:
        return db.get_table_info(
            table_names=[
                table.strip()
                for table in table_names.split(",")
            ]
        )

    except Exception as e:
        return f"Schema inspection failed: {str(e)}"


@tool
def execute_sql(query: str) -> str:
    """
    Execute a read-only SQL SELECT query against the database.
    Only SELECT and read-only CTE queries are allowed.
    """

    # Allow only SELECT or WITH queries
    if not re.match(r"^\s*(SELECT|WITH)\b", query, re.IGNORECASE):
        return "Error: Only SELECT queries are allowed."

    try:
        # Open database in read-only mode
        connection = sqlite3.connect(
            f"file:{DATABASE_PATH}?mode=ro",
            uri=True
        )

        try:
            cursor = connection.execute(query)
            rows = cursor.fetchall()

            return str(rows)

        finally:
            connection.close()

    except sqlite3.Error as e:
        return f"SQL execution error: {str(e)}"
