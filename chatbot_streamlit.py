
import streamlit as st
from langchain_openai import ChatOpenAI
from openai import APIStatusError

st.set_page_config(
    page_title="👻Chatbot",
    page_icon="😎",
    layout="centered"
)

st.title("👻 Your AI Chatbot assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display previous chat messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Connect to Ollama Cloud
llm = ChatOpenAI(
    model="gemma4:31b",
    api_key=st.secrets["OLLAMA_API_KEY"],
    base_url="https://ollama.com/v1"
)

# Get user input
user_prompt = st.chat_input("Ask me your question?")

if user_prompt:

    with st.chat_message("user"):
        st.markdown(user_prompt)

    st.session_state.chat_history.append({
        "role": "user",
        "content": user_prompt
    })

    try:
        response = llm.invoke(
            input=[
                {"role": "system", "content": "You are a helpful assistant"},
                *st.session_state.chat_history
            ]
        )

        assistant_response = response.content

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": assistant_response
        })

        with st.chat_message("assistant"):
            st.markdown(assistant_response)

    except APIStatusError as e:
        st.error(f"API Error: {e.status_code}")
        print("Error details:", e.response.text)

    except Exception as e:
        st.error("Something went wrong. Check the app logs.")
        print("Error details:", str(e))
