# Digital KriShi Assistant For the Farmers where they can get real-time information about weather, soil conditions, and crop management.


import streamlit as st
from streamlit_chat import message
from dotenv import load_dotenv
import os
from openai import OpenAI


def init():
    load_dotenv()

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        st.error("⚠️ OPENROUTER_API_KEY is not set in your .env file.")
        st.stop()

    st.set_page_config(
        page_title="Farmer Assistant",
        page_icon="🤖",
        layout="centered"
    )

def get_openrouter_response(messages):
    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY")
    )

    safe_max_tokens = 3600

    completion = client.chat.completions.create(
        model="openai/gpt-4o",
        messages=messages,
        max_tokens=safe_max_tokens
    )

    return completion.choices[0].message.content


def main():
    init()

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "system", "content": "You are a helpful assistant."}
        ]

    st.header("Hi KriShi BonDhu 🤖")

   
    user_input = st.text_input("Your message:", key="user_input")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.spinner("Thinking..."):
            response_content = get_openrouter_response(st.session_state.messages)
        st.session_state.messages.append({"role": "assistant", "content": response_content})

  
    for i, msg in enumerate(st.session_state.messages[1:]):
        if msg["role"] == "user":
            message(msg["content"], is_user=True, key=f"user_{i}")
        else:
            message(msg["content"], is_user=False, key=f"ai_{i}")


if __name__ == "__main__":
    main()
