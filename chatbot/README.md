# AI-Powered SQL Assistant

Ask questions about your data in plain English. The app uses the Gemini API to generate SQL, executes it on PostgreSQL, and shows you the results, 
all through a simple Streamlit interface.

> Example: *"Show me the top 5 customers by no of orders"* → SQL is generated → query runs on PostgreSQL → results appear in a table.

## Features

- Natural language -> SQL conversion using Gemini
- Automatic query execution on PostgreSQL
- Results displayed in an interactive Streamlit UI
- Prompt engineering tuned for reliable SQL generation

## What You'll Learn

- Building your first AI application
- Using the Gemini API with Python
- Converting natural language into SQL
- Executing SQL queries on PostgreSQL
- Building a frontend with Streamlit
- Prompt engineering for reliable SQL generation
- Structuring an end-to-end AI application

## Tech Stack

- **Language:** Python
- **LLM:** Google Gemini API ([Google AI Studio](https://aistudio.google.com/api-keys))
- **Database:** PostgreSQL
- **Frontend:** Streamlit

## How It Works

```
User question (English)
        ↓
Prompt + DB schema  →  Gemini API
        ↓
Generated SQL
        ↓
PostgreSQL (execute)
        ↓
Results shown in Streamlit
```

## 📁 Project Structure

```
chatbot/
├── app.py            # Streamlit app (UI + main flow)
├── demo.py           # Demo / experiments with the Gemini API
├── postgresdb.py     # PostgreSQL connection and query execution
├── requirements.txt  # Python dependencies
├── .env              # Secrets (not committed)
└── .gitignore
```

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/<your-username>/chatbot.git
cd chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Get a Gemini API key

Create a key in [Google AI Studio](https://aistudio.google.com/api-keys).

### 5. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
DB_HOST=localhost
DB_PORT=5432
DB_NAME=your_database
DB_USER=your_user
DB_PASSWORD=your_password
```

> ⚠️ Never commit `.env` or hardcode passwords in your code. Make sure `.env` is in `.gitignore`.

### 6. Run the app

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

## Prompt Engineering Tips Used

- Provide the table schema (tables, columns, types) in the prompt
- Ask the model to return **only** SQL, with no explanations or markdown
- Restrict output to `SELECT` queries for safety
- Give a few example question -> SQL pairs (few-shot prompting)

## Safety Notes

- Only allow read-only (`SELECT`) queries from generated SQL
- Use a database user with read-only permissions
- Validate or sanitize generated SQL before executing it

## Back to Main Repo

See the [AI Engineering](../README.md) overview for other projects.
