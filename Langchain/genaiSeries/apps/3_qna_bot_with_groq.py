from dotenv import load_dotenv
load_dotenv()

import os
os.environ["TAVILY_API_KEY"]=os.getenv("TAVILY_API_KEY")
os.environ["GROQ_API_KEY"]=os.getenv("GROQ_API_KEY")

from langchain_tavily import TavilySearch
from langgraph.checkpoint.memory import InMemorySaver
from langchain_groq import ChatGroq
from langchain.agents import create_agent
import streamlit as st

# llm
llm = ChatGroq(model="openai/gpt-oss-20b", streaming=True)

#tool
search_tool  = TavilySearch(max_results=1)

#memory
# memory = MemorySaver()
if "memory" not in st.session_state:
    st.session_state.memory = InMemorySaver()
    st.session_state.history=[]

#agent
agent = create_agent(
    model=llm,
    tools=[search_tool],
    checkpointer=st.session_state.memory,
    system_prompt="You are a ai agent and can search as a google as well"
)

print(st.session_state.memory)

### Building web interface
st.subheader("QuickAnswer - Answer at the speed of thought")

for message in st.session_state.history:
    role = message['role']
    content = message['content']
    st.chat_message(role).markdown(content)

query = st.chat_input("Ask Anything?")
if query:
    st.chat_message("user").markdown(query)
    st.session_state.history.append({"role":"user", "content":query})

    response = agent.stream(
        {"messages":[{"role":"user", "content":query}]},
        {"configurable": {"thread_id": "1"}},
        stream_mode="messages"
    )
    # answer = response['messages'][-1].content
    # st.chat_message("ai").markdown(answer)

    # st.session_state.history.append({"role":"ai", "content":answer})


    # chunk
    ai_container = st.chat_message("ai")
    with ai_container:
        space = st.empty()

        message = ""

        for chunk in response:
            message = message + chunk[0].content
            space.write(message)
        
        st.session_state.history.append({"role":"ai", "content":message})


