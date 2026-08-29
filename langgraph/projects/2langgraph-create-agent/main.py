import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_tavily import TavilySearch
from langchain.agents import create_agent
load_dotenv()


tavily_tool = TavilySearch(
    max_results=1
)

llm = ChatOpenAI(model="gpt-5-nano", api_key=os.getenv("OPEN_API_KEY"),temperature=0)

agent = create_agent(
    model=llm,
    tools=[tavily_tool],
)

while True:

    user_input = input("User: ")

    # Quit
    if user_input.lower().strip() == "q":
        print("Goodbye!")
        break

    # Ignore empty input
    if not user_input.strip():
        continue

    # Invoke agent
    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": user_input
                }
            ]
        }
    )

    # Print final answer
    print("\nAI:", response["messages"][-1].content)
    print()