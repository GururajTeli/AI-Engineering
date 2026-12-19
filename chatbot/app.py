import json

# pandas turns query results into a table (DataFrame)
import pandas as pd
# Streamlit builds the web UI
import streamlit as st
# Loads secrets (like the Gemini API key) from the .env file
from dotenv import load_dotenv
# Gemini SDK
from google import genai
from google.genai import types
from pydantic import BaseModel

# Our own database helpers (from postgresdb.py)
from postgresdb import execute_query, get_schema

# Read the .env file so the API key is available
load_dotenv()

# Page title and icon shown in the browser tab, plus the heading on the page
st.set_page_config(page_title="Ask your orders data", page_icon="📊")
st.title("📊 Ask your orders data")


# The JSON shape we want Gemini to reply with
class QueryResult(BaseModel):
    sql: str        # the generated SQL query
    question: str   # the user's original question


# Create the Gemini client once and reuse it (Streamlit reruns the script on every action)
@st.cache_resource
def get_client():
    return genai.Client()


# Fetch the orders table schema once and cache it, so we don't hit the DB every rerun
@st.cache_data
def load_schema():
    return get_schema("orders")


client = get_client()
schema = load_schema()

# Create the chat history list the first time the app loads
# (session_state keeps data between reruns)
if "history" not in st.session_state:
    st.session_state.history = []

# Redraw all past questions and answers on every rerun
for turn in st.session_state.history:
    # Show the user's question
    with st.chat_message("user"):
        st.write(turn["question"])
    # Show either the error, or the SQL and its result table
    with st.chat_message("assistant"):
        if turn.get("error"):
            st.error(turn["error"])
        else:
            st.code(turn["sql"], language="sql")
            st.dataframe(turn["dataframe"])

# Chat input box at the bottom of the page
user_input = st.chat_input("Ask a question about the orders table...")

# Runs only when the user submits a new question
if user_input:
    # Show the new question right away
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        # This dictionary collects everything about this question
        # so we can save it to history later
        turn = {"question": user_input}

        # Show a loading spinner while we work
        with st.spinner("Generating SQL..."):
            # Prompt = user's question + table schema
            prompt = f"""write a sql based on the question below:
            {user_input}
            use below orders table schema
            {schema}
            """
            try:
                # Ask Gemini for SQL, forcing a JSON reply that matches QueryResult
                response = client.models.generate_content(
                    model="gemini-3.5-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=QueryResult,
                    ),
                )
                # Convert the JSON text into a Python dictionary
                json_response = json.loads(response.text)

                # Pull out the SQL, display it, and save it
                final_sql = json_response["sql"]
                st.code(final_sql, language="sql")
                turn["sql"] = final_sql

                # Run the SQL on the database and build a table from the result
                columns, rows = execute_query(final_sql)
                df = pd.DataFrame(rows, columns=columns)
                st.dataframe(df)
                turn["dataframe"] = df
            except Exception as e:
                # If anything fails (bad SQL, API error, etc.), show the error
                st.error(f"Something went wrong: {e}")
                turn["error"] = str(e)

        # Save this question and its result so it shows up on the next rerun
        st.session_state.history.append(turn)