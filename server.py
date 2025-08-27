import streamlit as st
import requests
import json

st.set_page_config(page_title="Ollama Chat", layout="wide")

st.title("💬 Chat with Ollama (Local)")

# Session state to store conversation
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Chat input
user_input = st.chat_input("Type your message...")

if user_input:
    # Store user message
    st.session_state["messages"].append({"role": "user", "content": user_input})

    # Call Ollama API
    url = "http://localhost:11434/api/generate"
    payload = {"model": "llama3", "prompt": user_input}
    response = requests.post(url, json=payload, stream=True)

    model_reply = ""
    for line in response.iter_lines():
        if line:
            msg = json.loads(line.decode("utf-8"))
            if "response" in msg:
                model_reply += msg["response"]

    # Store assistant response
    st.session_state["messages"].append({"role": "assistant", "content": model_reply})

# Display chat messages
for msg in st.session_state["messages"]:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["content"])
    else:
        st.chat_message("assistant").write(msg["content"])