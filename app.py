import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

st.title("Kiru - AI Assistant")

if "conversation" not in st.session_state:
    st.session_state.conversation = [
        {"role": "system", "content": "You are a helpful personal assistant."}
    ]

for msg in st.session_state.conversation[1:]:
    st.chat_message(msg["role"]).write(msg["content"])

user_input = st.chat_input("Ask me anything...")
if user_input:
    st.session_state.conversation.append({"role": "user", "content": user_input})
    st.chat_message("user").write(user_input)

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.conversation,
    )
    reply = response.choices[0].message.content
    st.session_state.conversation.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)
