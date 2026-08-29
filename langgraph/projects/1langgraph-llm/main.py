# create a chatbot using langgraph and langchain_ollama

from typing import List, Dict
import operator
from langgraph.graph import StateGraph, START, END
from langchain_core.messages import SystemMessage,AIMessage,AnyMessage,HumanMessage

from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="gpt-oss:120b-cloud",
    temperature=0,
    # other params...
)

# define state
class State(Dict):
    messages: List[Dict[str,str]]

#Initialize stategraph
graph_builder = StateGraph(State)


def chatbot(state:State):
    response = llm.invoke(state['messages'])
    state['messages'].append({"role":"assistant","content":response.content}) 
    return {"messages": state['messages']}

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)
graph = graph_builder.compile()


# stream updates
def stream_graph_updates(user_input: str):
    state = {"messages":[{"role":"user","content":user_input}]}
    for event in graph.stream(state):
        for value in event.values():
            print("Assistant:", value["messages"][-1]["content"])


# Run chatbot in loop
if __name__ == "__main__":
    while True:
        try:
            user_input = input("User: ")
            if user_input.lower() in ["exit", "quit","q"]:
                print("Goodbye!")
                break
            stream_graph_updates(user_input)
        except Exception as e:
            print(f"An error occurred: {e}")
            break
