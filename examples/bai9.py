from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from utils import ask

class State(TypedDict):
    topic: str
    draft: str
    verdict: str
    tries: int

def write(state: State):
    return {"draft": ask(f"Viết đoạn giới thiệu về {state['topic']}."),
            "tries": state["tries"] + 1}

def check(state: State):
    # Tiêu chí xác định được thì kiểm tra bằng code, không cần LLM.
    count = len(state["draft"].split())
    return {"verdict": "OK" if 0 < count < 80 else "INVALID"}

def route(state: State):
    if state["verdict"] == "OK" or state["tries"] >= 3:
        return "done"
    return "retry"

g = StateGraph(State)
g.add_node("write", write)
g.add_node("check", check)
g.add_edge(START, "write")
g.add_edge("write", "check")
g.add_conditional_edges("check", route, {"retry": "write", "done": END})
app = g.compile()

if __name__ == "__main__":
    out = app.invoke({"topic": "LangGraph", "tries": 0}, config={"recursion_limit": 10})
    print(out["tries"], out["verdict"], out["draft"])
