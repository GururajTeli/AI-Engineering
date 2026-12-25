# AI Engineering

A hands-on collection of projects documenting my AI Engineering journey. Instead of learning AI through theory alone, every project here is a practical, end-to-end application built with modern AI tools.

## Goal

Learn AI Engineering by building. Each project focuses on a real use case.

## Projects

| # | Project | What it does | Built with |
|---|---|---|---|
| 1 | [AI-powered SQL Assistant](chatbot/) | Turns plain-English questions into SQL for a PostgreSQL database | Gemini API, PostgreSQL, Streamlit, Python |
| 2 | [AI Data Agent](AI_data_agent/) | An agent that explores the database, runs SQL, explains results and answers general questions | OpenAI, LangChain, PostgreSQL, Streamlit, Python |

## Topics I'm Covering

- Building AI applications with LLM APIs
- Prompt engineering for reliable, structured outputs
- Connecting LLMs to databases and external tools
- Building AI agents that use tools with LangChain
- Building quick frontends with Streamlit
- Structuring end-to-end AI applications

## 🗂️ Repository Structure

```
AI-Engineering/
├── README.md             # You are here
├── chatbot/              # Project 1: AI-powered SQL Assistant
│   └── README.md
├── AI_data-agent/        # Project 2: AI Data Agent (LangChain)
│   └── README.md
└── <future-projects>/
```

Each project is self-contained with its own `README.md` and dependencies.

## A Note on Secrets

Never commit API keys or database passwords. Keep credentials in a `.env` file that is listed in `.gitignore`.
