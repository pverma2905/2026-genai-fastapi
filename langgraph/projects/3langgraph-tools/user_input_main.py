import os

from dotenv import load_dotenv
from langchain_tavily import TavilySearch
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langchain_core.tools import tool

from langgraph.graph import StateGraph, MessagesState, START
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


# --------------------------------------------------
# 3. Create custom tools
# --------------------------------------------------

@tool
def add(a: int, b: int) -> int:
    """Add two numbers."""
    print(">>> ADD TOOL EXECUTED")
    return a + b


@tool
def multiply(a: int, b: int) -> int:
    """Multiply two numbers."""
    print(">>> MULTIPLY TOOL EXECUTED")
    return a * b


# --------------------------------------------------
# 4. Put all tools into a list
# --------------------------------------------------

tools = [
    tavily_tool,
    add,
    multiply
]


# --------------------------------------------------
# 5. Create OpenAI LLM
# --------------------------------------------------

llm = ChatOpenAI(
    model="gpt-5-nano",
    api_key=os.getenv("OPEN_API_KEY"),
    temperature=0
)


# --------------------------------------------------
# 6. Bind tools to LLM
# --------------------------------------------------

llm_with_tools = llm.bind_tools(tools)


# --------------------------------------------------
# 7. Create chatbot node
# --------------------------------------------------

def chatbot(state: MessagesState):

    response = llm_with_tools.invoke(
        state["messages"]
    )

    print("\n===== LLM RESPONSE =====")
    print("Content:", response.content)
    print("Tool Calls:", response.tool_calls)

    return {
        "messages": [response]
    }


# --------------------------------------------------
# 8. Create ToolNode
# --------------------------------------------------

tool_node = ToolNode(tools)


# --------------------------------------------------
# 9. Create StateGraph
# --------------------------------------------------

graph_builder = StateGraph(MessagesState)


# --------------------------------------------------
# 10. Add nodes
# --------------------------------------------------

graph_builder.add_node(
    "chatbot",
    chatbot
)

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

graph_builder.add_conditional_edges(
    "chatbot",
    tools_condition
)


# --------------------------------------------------
# 13. tools → chatbot
# --------------------------------------------------

graph_builder.add_edge(
    "tools",
    "chatbot"
)


# --------------------------------------------------
# 14. Compile graph
# --------------------------------------------------

graph = graph_builder.compile()


# --------------------------------------------------
# 15. Interactive Chat
# --------------------------------------------------

print("\n======================================")
print("       LangGraph Tool Agent")
print("======================================")
print("Type 'q' to quit.")
print("======================================\n")


while True:

    user_input = input("User: ")

    # ----------------------------------------------
    # Quit
    # ----------------------------------------------

    if user_input.lower().strip() == "q":
        print("\nGoodbye!")
        break

    # ----------------------------------------------
    # Ignore empty input
    # ----------------------------------------------

    if not user_input.strip():
        continue

    # ----------------------------------------------
    # Send user message to graph
    # ----------------------------------------------

    response = graph.invoke(
        {
            "messages": [
                HumanMessage(
                    content=user_input
                )
            ]
        }
    )

    # ----------------------------------------------
    # Get final AI response
    # ----------------------------------------------

    final_message = response["messages"][-1]

    print("\nAI:", final_message.content)
    print()