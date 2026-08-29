from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
## short term
# from langgraph.checkpoint.memory import InMemorySaver

## long term
from langgraph.checkpoint.postgres import PostgresSaver

from typing_extensions import TypedDict, Annotated
import operator
from langchain_groq import ChatGroq
from langchain_core.messages import AnyMessage, HumanMessage, SystemMessage, AIMessage

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-20b")

# typeDict:- it create a dicrtionary with predefined keys and values types
# messages and llm_calls are keys of the dictionary
# list[AnyMessage]: A list that can store differnt type of messges


class MessageState(TypedDict):
    messages:Annotated[list[AnyMessage],operator.add]
    llm_calls:int

def chatbot_node(state:MessageState):
    print("Agent is reponding...")
    response = llm.invoke(
        [
            SystemMessage(
                content=(
                    "You area helpful AI assistant"
                    "Use Conversation memeory properly"
                    "and answer based on previous message"
                )
            )
        ]
        + state["messages"]
    )

    # Return only update
    return {
        "messages":[response],
        "llm_calls": state.get("llm_calls",0) + 1
    }


builder = StateGraph(MessageState)

builder.add_node("chatbot",chatbot_node)
builder.add_edge(START,"chatbot")
builder.add_edge("chatbot",END)
# memory = InMemorySaver()
DB_URI = "postgresql://postgres:postgres@localhost:5433/postgres"

# Automatically manages connection pool setup and teardown
with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
    # Crucial step: Creates tables if they do not exist
    checkpointer.setup() 
    
    # Compile graph with persistence
    app = builder.compile(checkpointer=checkpointer)

    config = {
        "configurable":{
            "thread_id":"user_1"
        }
    }

    # result = app.invoke({
    #         "messages":[
    #             HumanMessage(content="my name is Aarohi")
    #         ],
    #         "llm_calls":0
    #     },
    #     config=config
    # )

    # print("\nAI REPONSE 1:")
    # print(result["messages"][-1].content)


    result = app.invoke({
            "messages":[
                HumanMessage(content="what is my name?")
            ],
            "llm_calls":0
        },
        config=config
    )

    print("\nAI REPONSE 1:")
    print(result["messages"][-1].content)

