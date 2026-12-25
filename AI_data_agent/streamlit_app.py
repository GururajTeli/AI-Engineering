import ast
import json
import uuid
from itertools import groupby
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_core.messages import messages_from_dict, messages_to_dict
from langchain_openai import ChatOpenAI

from agent_tools import execute_query, get_schema

load_dotenv()

HISTORY_FILE = Path(__file__).with_name("chat_history.json")


# Same setup as data_agent.py. It is repeated here because importing
# data_agent would start its input() loop.
@st.cache_resource
def get_agent():
    return create_agent(
        model=ChatOpenAI(model="gpt-6-luna"),
        tools=[execute_query, get_schema],
        system_prompt="You are a PostgreSQL expert. Use tools when necessary.",
    )


def load_chats():
    if not HISTORY_FILE.exists():
        return {}
    data = json.loads(HISTORY_FILE.read_text(encoding="utf-8"))
    return {
        cid: {"title": c["title"], "messages": messages_from_dict(c["messages"])}
        for cid, c in data.items()
    }


def save_chats():
    data = {
        cid: {"title": c["title"], "messages": messages_to_dict(c["messages"])}
        for cid, c in st.session_state.chats.items()
    }
    HISTORY_FILE.write_text(json.dumps(data, default=str), encoding="utf-8")


def to_table(content):
    """Turn a tool result into table rows, or return None if it is not tabular."""
    data = content
    if isinstance(content, str):
        for parse in (json.loads, ast.literal_eval):
            try:
                data = parse(content)
                break
            except (ValueError, SyntaxError, TypeError):
                pass
    if isinstance(data, dict) and {"columns", "rows"} <= data.keys():
        return [dict(zip(data["columns"], row)) for row in data["rows"]]
    if isinstance(data, list) and data and all(isinstance(r, (dict, list, tuple)) for r in data):
        return data
    return None


def show_tool_call(call, result):
    with st.expander(f"🔧 {call['name']}"):
        for name, value in call["args"].items():
            if name.lower() in ("query", "sql", "sql_query"):
                st.code(value, language="sql")
            else:
                st.caption(name)
                st.code(str(value), language=None)
        if result is None:
            st.write("No result returned.")
        elif result.status == "error":
            st.error(str(result.content))
        elif (rows := to_table(result.content)) is not None:
            st.dataframe(rows, use_container_width=True)
        else:
            st.code(str(result.content), language=None, wrap_lines=True)


def show_messages(messages, show_tools):
    results = {m.tool_call_id: m for m in messages if m.type == "tool"}
    # One assistant block per question, so all its steps share one avatar
    for is_user, group in groupby(messages, key=lambda m: m.type == "human"):
        if is_user:
            for message in group:
                with st.chat_message("user"):
                    st.markdown(message.text)
            continue
        with st.chat_message("assistant"):
            for message in group:
                if message.type != "ai":
                    continue
                # With the toggle off, skip text that only introduces a tool call
                if message.text and (show_tools or not message.tool_calls):
                    st.markdown(message.text)
                if show_tools:
                    for call in message.tool_calls:
                        show_tool_call(call, results.get(call["id"]))


st.set_page_config(page_title="SQL Data Agent", page_icon="🗄️", layout="wide")


def open_new_chat():
    chats = st.session_state.chats
    # Reuse an empty chat so repeated clicks do not pile up blank entries
    empty = next((cid for cid, c in chats.items() if not c["messages"]), None)
    if empty is None:
        empty = uuid.uuid4().hex
        chats[empty] = {"title": "New chat", "messages": []}
    st.session_state.current = empty


def delete_chat(cid):
    del st.session_state.chats[cid]
    save_chats()
    if cid == st.session_state.current:
        open_new_chat()


if "chats" not in st.session_state:
    st.session_state.chats = load_chats()
    open_new_chat()

chats = st.session_state.chats

with st.sidebar:
    st.header("🗄️ SQL Data Agent")
    show_tools = st.toggle("Show tool calls", value=True)
    st.button("➕ New chat", on_click=open_new_chat, use_container_width=True)
    st.subheader("Chat history")
    for cid, chat in reversed(list(chats.items())):
        open_col, delete_col = st.columns([5, 1])
        open_col.button(
            chat["title"],
            key=f"open_{cid}",
            type="primary" if cid == st.session_state.current else "secondary",
            on_click=st.session_state.update,
            kwargs={"current": cid},
            use_container_width=True,
        )
        delete_col.button(
            "🗑️", key=f"delete_{cid}", help="Delete chat",
            on_click=delete_chat, args=(cid,),
        )

current = chats[st.session_state.current]
history = current["messages"]

st.title(current["title"] if history else "Ask your data anything")
show_messages(history, show_tools)

if question := st.chat_input("Ask your question..."):
    with st.chat_message("user"):
        st.markdown(question)
    try:
        with st.spinner("Working on it..."):
            response = get_agent().invoke(
                {"messages": history + [{"role": "user", "content": question}]}
            )
    except Exception as error:
        st.error(f"Could not get an answer: {error}")
    else:
        if not history:
            current["title"] = question[:40]
        current["messages"] = response["messages"]
        save_chats()
        st.rerun()