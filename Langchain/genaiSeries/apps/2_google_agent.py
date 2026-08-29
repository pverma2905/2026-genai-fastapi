# google agent

#load env
from dotenv import load_dotenv
load_dotenv()

#env key
import os
os.environ["TAVILY_API_KEY"]=os.getenv("TAVILY_API_KEY")
os.environ["OPENAI_API_KEY"]=os.getenv("OPEN_API_KEY")

#llm
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model="gpt-5-nano-2025-08-07")

#tool
from langchain_tavily import TavilySearch
search_tool  = TavilySearch(max_results=1)

# memory
from langgraph.checkpoint.memory import MemorySaver

#agent
from langchain.agents import create_agent

agent = create_agent(
    model=llm,
    tools=[search_tool],
    system_prompt="You are a helpful AI assistant.",
    checkpointer=MemorySaver(),
)

while True:
    query = input("User: ")
    if query.lower()=="quit":
        print("Good Bye")
        break;

    response = agent.invoke({"messages":[{"role":"user","content":query}]},{"configurable": {"thread_id": "1"}})
    print(response["messages"][-1].content)
