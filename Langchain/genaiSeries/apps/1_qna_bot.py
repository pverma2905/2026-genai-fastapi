from dotenv import load_dotenv
load_dotenv()  # take environment variables from .env.

from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st


import os
os.environ["OPENAI_API_KEY"] = os.getenv("OPEN_API_KEY")

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

st.title("Ask buddy AI QnA Bot")
st.markdown("My Qna Bot with langchain and Google Gemini !")

if "messages" not in st.session_state:
    st.session_state.messages = [];

for message in st.session_state.messages:
    role = message["role"]
    content = message["content"]
    st.chat_message(role).markdown(content)

query = st.chat_input("Ask Anything..?")
if query:
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("user").markdown(query)
    res = llm.invoke(query)
    st.chat_message("ai").markdown(res.content)
    st.session_state.messages.append({"role": "ai", "content": res.content})
    

