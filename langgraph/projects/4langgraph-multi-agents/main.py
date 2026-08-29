from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langchain_tavily import TavilySearch
from langchain_core.tools import tool
from langgraph_supervisor import create_supervisor
from dotenv import load_dotenv

import os


# ============================================================
# 1. Load environment variables
# ============================================================

load_dotenv()


# ============================================================
# 2. Tavily Tool
# ============================================================

tavily_tool = TavilySearch(
    max_results=1
)


# ============================================================
# 3. Math Tools
# ============================================================

@tool
def add(a: int, b: int) -> int:
    """
    Add a and b.
    """
    return a + b


@tool
def multiply(a: int, b: int) -> int:
    """
    Multiply a and b.
    """
    return a * b


# ============================================================
# 4. LLM
# ============================================================

llm = ChatOpenAI(
    model="gpt-5-nano",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0
)


# ============================================================
# 5. Math Agent
# ============================================================

math_agent = create_agent(
    model=llm,
    tools=[
        add,
        multiply
    ],
    system_prompt="""
You are a math expert.

Your job is to solve mathematical problems.

Always use the appropriate math tool.

Available tools:
- add
- multiply

Use one tool at a time.
Do not perform web searches.
""",
    name="math_expert"
)


# ============================================================
# 6. Research Agent
# ============================================================

research_agent = create_agent(
    model=llm,
    tools=[
        tavily_tool
    ],
    system_prompt="""
You are a world-class research expert.

Your job is to answer questions that require
current information or web research.

Always use Tavily when web/current information
is required.

Do not perform mathematical calculations.
""",
    name="research_expert"
)


# ============================================================
# 7. Supervisor
# ============================================================

supervisor = create_supervisor(
    agents=[
        research_agent,
        math_agent
    ],
    model=llm,
    prompt="""
You are a team supervisor.

You manage two specialized agents:

1. research_expert
   - Current information
   - Web research
   - Tavily search

2. math_expert
   - Mathematical problems
   - Addition
   - Multiplication

Routing rules:

- If the user asks about current information,
  news, research, or web information,
  delegate to research_expert.

- If the user asks a mathematical question,
  delegate to math_expert.

- Do not solve specialized tasks yourself.
  Delegate them to the appropriate expert.
"""
)


# ============================================================
# 8. Compile Supervisor
# ============================================================

app = supervisor.compile()


# ============================================================
# 9. Invoke
# ============================================================

result = app.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": "What is weather delhi today and after tempreture multiply it by 2 and add 5?"
            }
        ]
    }
)


# ============================================================
# 10. Print Messages
# ============================================================

for message in result["messages"]:
    message.pretty_print()

