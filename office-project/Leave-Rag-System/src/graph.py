from langgraph.graph import StateGraph,START,END

from .state import LeaveState
from .nodes import retrieve_node,answer_node



graph=StateGraph(LeaveState)



graph.add_node(
    "retrieve",
    retrieve_node
)


graph.add_node(
    "answer",
    answer_node
)



graph.add_edge(
    START,
    "retrieve"
)


graph.add_edge(
    "retrieve",
    "answer"
)


graph.add_edge(
    "answer",
    END
)



leave_graph=graph.compile()