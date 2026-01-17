import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()

client = OpenAI(
    api_key=os.getenv("AIPIPE_API_KEY"),
    base_url=os.getenv("AIPIPE_API_BASE_URL")
)

st.title("Prompt-Driven Chatbot (AIpipe)")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# System prompt
system_prompt = st.text_area(
    "System Prompt",
    value="You are a concise, accurate assistant."
)

# Temperature control
temperature = st.slider(
    "Temperature",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.05
)

# User input
user_input = st.text_input("Your message")

# Send button
if st.button("Send") and user_input:
    st.session_state.chat_history.append(
        {"role": "user", "content": user_input}
    )

    messages = (
        [{"role": "system", "content": system_prompt}]
        + st.session_state.chat_history
    )

    response = client.chat.completions.create(
        model="gpt-4o-mini",  # or any model AIpipe supports
        messages=messages,
        temperature=temperature,
        max_tokens=300
    )

    reply = response.choices[0].message.content

    st.session_state.chat_history.append(
        {"role": "assistant", "content": reply}
    )

# Display conversation
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(f"**You:** {msg['content']}")
    else:
        st.markdown(f"**Bot:** {msg['content']}")
