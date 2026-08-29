import os

from dotenv import load_dotenv
from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool

from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode, tools_condition


# --------------------------------------------------
# 1. Load environment variables
# --------------------------------------------------

load_dotenv()


# --------------------------------------------------
# 2. Create Tavily Search Tool
# --------------------------------------------------

tavily_tool = TavilySearch(
    max_results=1
)

@tool
def add(a:int, b:int) -> int:
    """
    Add a and b
    """
    return a + b

@tool
def multiply(a:int, b:int) -> int:
    """
    Multiply a and b
    """
    return a * b


# --------------------------------------------------
# 3. Put tools into a list
# --------------------------------------------------

tools = [
    tavily_tool,
    add,
    multiply
]


# --------------------------------------------------
# 4. Create OpenAI LLM
# --------------------------------------------------

llm = ChatOpenAI(
    model="gpt-5-nano",
    api_key=os.getenv("OPEN_API_KEY"),
    temperature=0
)


# --------------------------------------------------
# 5. Bind tools to LLM
# --------------------------------------------------

# This tells the LLM:
# "You have access to Tavily."
#
# It does NOT execute Tavily.
llm_with_tools = llm.bind_tools(tools)


# --------------------------------------------------
# 6. Create chatbot node
# --------------------------------------------------

def chatbot(state: MessagesState):

    # Send the conversation to the LLM
    response = llm_with_tools.invoke(
        state["messages"]
    )

    print("\n===== LLM RAW RESPONSE =====")
    print(response)
    print("TOOL CALLS:")
    print(response.tool_calls)

    # Add the LLM response to messages
    return {
        "messages": [response]
    }


# --------------------------------------------------
# 7. Create ToolNode
# --------------------------------------------------

# ToolNode actually executes the tool requested
# by the LLM.
tool_node = ToolNode(tools)


# --------------------------------------------------
# 8. Create StateGraph
# --------------------------------------------------

graph_builder = StateGraph(MessagesState)


# --------------------------------------------------
# 9. Add chatbot node
# --------------------------------------------------

graph_builder.add_node(
    "chatbot",
    chatbot
)


# --------------------------------------------------
# 10. Add tools node
# --------------------------------------------------

graph_builder.add_node(
    "tools",
    tool_node
)


# --------------------------------------------------
# 11. START → chatbot
# --------------------------------------------------

graph_builder.add_edge(
    START,
    "chatbot"
)


# --------------------------------------------------
# 12. chatbot → tools OR END
# --------------------------------------------------

# tools_condition checks whether the LLM
# requested a tool.
#
# If tool requested:
#
#     chatbot → tools
#
# If no tool requested:
#
#     chatbot → END
graph_builder.add_conditional_edges(
    "chatbot",
    tools_condition
)


# --------------------------------------------------
# 13. tools → chatbot
# --------------------------------------------------

# After Tavily executes, send its result
# back to the LLM.
graph_builder.add_edge(
    "tools",
    "chatbot"
)


# --------------------------------------------------
# 14. Compile the graph
# --------------------------------------------------

graph = graph_builder.compile()


# --------------------------------------------------
# 15. Invoke the graph
# --------------------------------------------------

response = graph.invoke(
    {
        "messages": [
            HumanMessage(
                # content="Use the add tool to calculate 10 + 20. Do not calculate it yourself."
                 content="latest new of ai?"
            )
        ]
    }
)


# --------------------------------------------------
# 16. Print all messages
# --------------------------------------------------

for message in response["messages"]:
    print("\n==============================")
    print("MESSAGE TYPE:", message)



# --------------------------------------------------
# 17. Print final answer
# --------------------------------------------------

print("\n====================")
print("FINAL ANSWER:")
print(
    response["messages"][-1].content
)