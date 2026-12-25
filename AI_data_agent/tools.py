import psycopg  # Imports PostgreSQL database adapter
import pandas as pd  # Imports Pandas for data handling
from sqlalchemy import create_engine  # Imports function to create database connection

# Database connection URL format
# postgresql+psycopg://USERNAME:PASSWORD@HOST:PORT/DATABASE

# Creates connection engine for PostgreSQL
engine = create_engine(
    "postgresql+psycopg://postgres:postgres123@localhost:5432/postgres"
)

# Defines a function to execute SQL queries
def execute_query(query):
    with engine.connect() as conn:  # Establishes database connection
        df = pd.read_sql(query, conn)  # Executes query and stores results in DataFrame

    return df.to_string(index=False)  # Returns query results

# Returns column names and data types for a given table
def get_schema():
    # Look up the table's structure in Postgres' built-in metadata
    query = f"""SELECT table_name, column_name, data_type FROM information_schema.columns
            WHERE table_schema = 'public' 
            ORDER BY table_name
            """
    schema = execute_query(query)
    return schema

# print(get_schema())