import psycopg  # Imports PostgreSQL database adapter
import pandas as pd  # Imports Pandas for data handling
from sqlalchemy import create_engine  # Imports function to create database connection
from langchain.tools import tool  # Converts Python functions into LangChain tools

# Database connection URL format
# postgresql+psycopg://USERNAME:PASSWORD@HOST:PORT/DATABASE

# Creates connection engine for PostgreSQL
engine = create_engine(
    "postgresql+psycopg://postgres:postgres123@localhost:5432/postgres"
)

@tool
def execute_query(query):
    """Executes a SQL query against the PostgreSQL database."""

    with engine.connect() as conn:
        df = pd.read_sql(query, conn)

    return df.to_string(index=False)


@tool
def get_schema():
    """Retrieves all table schema from the database."""

    query = """
        SELECT table_name, column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name
    """

    schema = execute_query.invoke({"query": query})
    return schema