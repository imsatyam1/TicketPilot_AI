from langgraph.graph import END, START, StateGraph

from app.graph.state import TravelState


def respond_to_request(state: TravelState) -> TravelState:
    request = state.get("user_request", "").strip()
    response = "What would you like help planning?" if not request else (
        "I can help with that. Please provide your origin, destination, and travel date "
        "to search flights."
    )
    return {"response": response}


def build_workflow():
    graph = StateGraph(TravelState)
    graph.add_node("respond", respond_to_request)
    graph.add_edge(START, "respond")
    graph.add_edge("respond", END)
    return graph.compile()
