from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from agent_tools import execute_query, get_schema

# Load API keys from .env
load_dotenv()

# Set up the LLM
model = ChatOpenAI(model="gpt-6-luna")

# Tools the agent can call
tools = [execute_query, get_schema]

# Create the SQL agent
agent = create_agent(
    model=model,
    tools=tools,
    system_prompt="You are a PostgreSQL expert. Use tools when necessary.",
)

# Chat loop: type "exit" to quit
while True:
    user_input = input("Ask your question: ")

    if user_input == "exit":
        break

    # Each question is sent without earlier chat history
    response = agent.invoke({"messages": [user_input]})

    # The last message is the final answer
    print(response["messages"][-1].text)