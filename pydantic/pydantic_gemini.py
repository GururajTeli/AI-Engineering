# Gemini SDK and helper to call the model
from google import genai
from google.genai import types

# Loads secret values (like GEMINI_API_KEY) from the .env file
from dotenv import load_dotenv

# Import BaseModel to define Pydantic models/schemas
from pydantic import BaseModel

import json

# Read the .env file so the API key is available
load_dotenv()

# Defines the JSON schema using pydantic that we want Gemini to reply with
class QuerySchema(BaseModel):
    query : str     # the generated SQL query
    question : str  # the user's original question

# Create the Gemini client (picks up the API key from the environment)
client = genai.Client()

# Send the prompt to Gemini and enforce a JSON response matching QuerySchema
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Give me SQL to get top 5 products by sales on orders table",
    config=types.GenerateContentConfig(
        response_mime_type="application/json",
        response_schema=QuerySchema
    )
)

print(type(response.text))

final_output = json.loads(response.text) # Convert JSON string into a Python dictionary
print(final_output)
print(type(final_output))
