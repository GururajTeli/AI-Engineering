# Gemini SDK and helper to call the model
from google import genai
from google.genai import types

# Loads secret values (like GEMINI_API_KEY) from the .env file
from dotenv import load_dotenv

import json
from pydantic import BaseModel

# Our own helper functions for the database (defined in postgresdb.py)
from postgresdb import execute_query, get_schema


# Defines the JSON shape we want Gemini to reply with
class QueryResult(BaseModel):
    sql : str        # the generated SQL query
    question : str   # the user's original question


# Read the .env file so the API key is available
load_dotenv()

# Create the Gemini client (picks up the API key from the environment)
client = genai.Client()

# Fetch column names and types of the "orders" table
# so Gemini knows what it can query
schema = get_schema("orders")

# Keep asking questions until the user types "exit"
while True:
    user_input = input("Ask your question : ")

    # Stop the program when the user types "exit"
    if user_input.lower() == "exit":
        break
    else:
        # Build the prompt: the user's question + the table schema
        prompt = f"""write a sql based on the question below:
        {user_input}
        Use the following PostgreSQL orders table schema:
        {schema}
        """

        # Send the prompt to Gemini and force the reply to be JSON
        # that matches the QueryResult structure
        response = client.models.generate_content(
            model="gemini-3.5-flash",contents=prompt,
            config=types.GenerateContentConfig(response_mime_type="application/json",
            response_schema=QueryResult),
        )

        # Convert the JSON text into a Python dictionary
        json_response = json.loads(response.text)

        # Pull out just the SQL query
        sql_query = json_response["sql"]
        # print("SQL Query : ", sql_query)

        # Run the generated SQL on the database and show the result
        query_result = execute_query(sql_query)
        print("Query Result : ", query_result)