from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from utils import ask

class State(TypedDict):
    topic: str
    outline: str
    article: str

def make_outline(state: State):
    return {"outline": ask(f"Lập dàn ý 3 ý cho bài viết về: {state['topic']}")}

def write(state: State):
    return {"article": ask(f"Viết bài ngắn theo dàn ý:\n{state['outline']}")}

g = StateGraph(State)
g.add_node("make_outline", make_outline)
g.add_node("write", write)
g.add_edge(START, "make_outline")
g.add_edge("make_outline", "write")
g.add_edge("write", END)
app = g.compile()

if __name__ == "__main__":
    result = app.invoke({"topic": "Multi-agent là gì"})
    print(result["article"])
    print(app.get_graph().draw_mermaid())   # in sơ đồ dạng Mermaid
