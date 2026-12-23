from langchain_core.tools import tool


@tool
def describe_flight_search_inputs() -> str:
    """Describe the information needed to search available flights."""
    return "Provide origin and destination airport codes and a departure date."
