# AI Data Agent: Chat With Your Database

What if you could ask **“Why did sales grow in 2020?”** and get a data-backed answer in seconds, without writing SQL?

In this 2–3 hour live, hands-on webinar, we’ll build an AI Data Agent from scratch. It understands your question, explores your database, writes and runs SQL, and explains the results in plain English.

> **Ask more than database questions:** the agent can also answer general questions, such as “What is an AI agent?” or “Explain SQL joins”. These answers come from the model’s own knowledge, not your database or a live web search. This works in the agent (`data_agent.py`) and the chat app (`streamlit_app.py`), not in `main.py`, which is built to return SQL only.

## What you’ll learn

- How AI agents and tools work
- Connecting an LLM to a Postgres database
- Building the agent with LangChain
- A chat app in Streamlit with conversation history
- Showing the SQL behind every answer

## Key terms

- **LLM (Large Language Model):** A model trained on large amounts of text that can understand and generate language, including SQL.
- **LangChain:** A Python framework for connecting LLMs to tools, data and application logic.
- **AI agent:** An LLM that decides which steps to take, calls tools, reads the results and continues until it can answer.
- **Tool:** A function the agent can call, such as reading the schema or running a query.
- **Schema:** The structure of a database: its tables, columns and data types.
- **Streamlit:** A Python library for building web apps without writing frontend code.

## How it works

![Diagram: the agent answers general questions directly, and uses the schema and SQL tools for database questions](agent_workflow.svg)

The agent decides the path itself, so the order of steps can vary. A failed SQL query stops the run with an error; the agent does not retry it automatically.

| Question type | Example | What happens |
|---|---|---|
| Database | “What were the total sales for each year?” | Reads the schema, runs SQL, explains the results |
| General | “What is LangChain?” | Answers directly, without querying the database |
| Follow-up (chat app) | “Now show only 2020” | Uses earlier messages to understand the question |

We build it in three stages:

| Stage | Script | What it does |
|---|---|---|
| 1. LLM + SQL | `main.py` | Sends the schema and question to the LLM, then runs the SQL it returns |
| 2. Agent | `data_agent.py` | The agent chooses when to call tools and explains the results. Each question is independent |
| 3. Chat app | `streamlit_app.py` | Web UI with conversation history and visible tool calls |

## Project structure

```text
.
├── main.py             # Stage 1: question + schema → LLM writes SQL → script runs it
├── tools.py            # Plain Python functions for main.py: run SQL, read the schema
├── data_agent.py       # Stage 2: terminal agent that picks tools and explains results
├── agent_tools.py      # LangChain @tool versions of the database functions (stages 2 and 3)
├── streamlit_app.py    # Stage 3: web chat with history, tool-call toggle and result tables
├── requirements.txt    # Python packages to install
├── README.md           # Project overview, setup and usage
├── agent_workflow.svg  # Diagram shown in this README
├── .env                # Your OpenAI API key (you create this; never commit it)
└── chat_history.json   # Saved chats (created by the app; never commit it)
```

## Prerequisites

- Python 3.10 or later
- PostgreSQL running locally, with some tables in the `public` schema
- An OpenAI API key

## Setup

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Windows: .venv\Scripts\activate
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project folder:

   ```env
   OPENAI_API_KEY=your-api-key
   ```

4. Check the database connection string in `tools.py` and `agent_tools.py`:

   ```text
   postgresql+psycopg://postgres:postgres123@localhost:5432/postgres
   ```

   Change the username, password, host, port or database name to match your setup.

## Run

```bash
python main.py                    # Stage 1 (type "exit" to quit)
python data_agent.py              # Stage 2 (type "exit" to quit)
streamlit run streamlit_app.py    # Stage 3 (opens in your browser)
```

## Using the chat app

- Start, reopen and delete chats from the sidebar.
- Use **Show tool calls** to see or hide the SQL and results behind each answer.
- Chats are saved locally in `chat_history.json`.

## Example questions

**About your database**

- What tables are in the database?
- What were the total sales for each year?
- Why did sales grow in 2020?

**Apart from the database** (stages 2 and 3)

- What is an AI agent?
- Explain the difference between an inner join and a left join.
- How can I make a slow SQL query faster?

The sales questions assume your database has sales data. For “why” questions, treat the answer as a lead to check: the data can show what changed, but may not prove the cause.

## Safety notes

This is a learning project, not a production setup.

- The app runs LLM-generated SQL as it is. Connect with a **read-only database user**, never an admin account.
- Your schema, questions and (in stages 2 and 3) query results are sent to OpenAI. Don’t use confidential or personal data.
- Don’t commit `.env`, `chat_history.json` or real passwords to Git.
