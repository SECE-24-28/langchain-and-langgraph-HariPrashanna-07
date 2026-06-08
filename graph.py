from typing import TypedDict
from langgraph.graph import StateGraph

class State(TypedDict):
    marks: str
    analysis: str

def analyze_marks(state):

    marks = state["marks"]

    analysis = f"""
    Analysis:
    {marks}

    Strengths:
    Good performance.

    Weakness:
    Needs improvement in low score subjects.
    """

    return {"analysis": analysis}

builder = StateGraph(State)

builder.add_node(
    "analyze",
    analyze_marks
)

builder.set_entry_point("analyze")

builder.set_finish_point("analyze")

graph = builder.compile()
