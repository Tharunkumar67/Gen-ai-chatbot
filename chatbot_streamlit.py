
from langchain_openai import ChatOpenAI
import streamlit as st
from openai import APIStatusError



st.set_page_config(
    page_title="👻Chatbot",
    page_icon="😎",
    layout="centered"
)
st.title("👻 Your AI Chatbot assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

##connect llm

try:
    response = llm.invoke(
        input=[
            {"role": "system", "content": "You are a helpful assistant"},
            *st.session_state.chat_history
        ]
    )

    assistant_response = response.content

except APIStatusError as e:
    st.error(f"API Error: {e.status_code}")
    print("Error details:", e.response.text)
    st.stop()

user_prompt=st.chat_input("Ask me your question?")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role":"user","content":user_prompt})
    response=llm.invoke(
        input=[{"role":"system","content":"You are a helpful assistant"},*st.session_state.chat_history]

    )
    assistant_response=response.content
    st.session_state.chat_history.append({"role":"assistant","content":assistant_response})
    with st.chat_message("assistant"):
        st.markdown(assistant_response)
