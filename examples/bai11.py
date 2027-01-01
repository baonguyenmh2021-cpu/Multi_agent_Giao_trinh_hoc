from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from utils import ask, parse_json

class State(TypedDict):
    goal: str
    subtasks: list[str]
    results: list[str]
    report: str

def planner(state: State):
    prompt = ('Chia mục tiêu thành 3 việc nhỏ. Chỉ trả JSON: {"subtasks": ["...", "..."]}\n'
              f"Mục tiêu: {state['goal']}")
    tasks = parse_json(ask(prompt, temperature=0))["subtasks"]
    if not isinstance(tasks, list) or not all(isinstance(t, str) and t.strip() for t in tasks):
        raise ValueError("subtasks phải là list các chuỗi không rỗng")
    if not 1 <= len(tasks) <= 5:
        raise ValueError("Cần từ 1 đến 5 subtasks")
    return {"subtasks": tasks}

def worker(state: State):
    results = [ask(f"Hoàn thành việc sau, ngắn gọn: {t}") for t in state["subtasks"]]
    return {"results": results}

def synthesizer(state: State):
    joined = "\n\n".join(state["results"])
    return {"report": ask(f"Gộp các kết quả sau thành báo cáo mạch lạc:\n{joined}")}

g = StateGraph(State)
g.add_node("planner", planner)
g.add_node("worker", worker)
g.add_node("synthesizer", synthesizer)
g.add_edge(START, "planner")
g.add_edge("planner", "worker")
g.add_edge("worker", "synthesizer")
g.add_edge("synthesizer", END)
app = g.compile()

if __name__ == "__main__":
    print(app.invoke({"goal": "So sánh 3 framework multi-agent"})["report"])
