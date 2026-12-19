# PostgreSQL driver for Python
import psycopg


# Runs any SQL query and returns (column names, rows)
def execute_query(query):
    # Open a connection to the database (closes automatically after the block)
    with psycopg.connect(
        host="localhost",
        port=5432,
        dbname="postgres",
        user="postgres",
        password = "postgres123"
    ) as conn:
        # A cursor is what actually runs the SQL
        with conn.cursor() as cur:
            cur.execute(query)

            # Get all result rows
            rows = cur.fetchall()

            # Get column names from the result (empty list if none)
            columns = [desc[0] for desc in cur.description] if cur.description else []
            return  columns, rows


# Returns column names and data types for a given table
def get_schema(table_name):
    # Look up the table's structure in Postgres' built-in metadata
    query = f"""SELECT column_name, data_type FROM information_schema.columns
            WHERE table_schema = 'public' 
            AND table_name = '{table_name}'
            """
    schema = execute_query(query)
    return schema

# print(get_schema("orders"))