from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from utils import ask, parse_json

class State(TypedDict):
    task: str
    draft: str
    feedback: str
    approved: bool
    round: int

def writer(state: State):
    prompt = state["task"]
    if state["feedback"]:
        prompt += (f"\n\nBản trước:\n{state['draft']}"
                   f"\n\nGóp ý cần sửa:\n{state['feedback']}")
    return {"draft": ask(prompt), "round": state["round"] + 1}

def critic(state: State):
    prompt = ('Chấm bài viết theo yêu cầu. Chỉ trả JSON: '
              '{"approved": true, "feedback": "..."}\n'
              f"Yêu cầu: {state['task']}\nBài viết: {state['draft']}")
    r = parse_json(ask(prompt, temperature=0))
    if type(r.get("approved")) is not bool or not isinstance(r.get("feedback"), str):
        raise ValueError("Critic output sai schema")
    return {"approved": r["approved"], "feedback": r["feedback"]}

def route(state: State):
    return "end" if state["approved"] or state["round"] >= 3 else "revise"

g = StateGraph(State)
g.add_node("writer", writer)
g.add_node("critic", critic)
g.add_edge(START, "writer")
g.add_edge("writer", "critic")
g.add_conditional_edges("critic", route, {"revise": "writer", "end": END})
app = g.compile()

if __name__ == "__main__":
    out = app.invoke({"task": "Viết cover letter dựa trên dữ kiện đã cung cấp, không bịa số liệu.",
                      "draft": "", "feedback": "", "approved": False, "round": 0})
    print(out["round"], out["approved"], out["draft"])
