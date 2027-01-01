from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from utils import ask

class State(TypedDict):
    question: str
    category: str
    answer: str

def classify(state: State):
    out = ask("Phân loại câu hỏi vào đúng một nhãn: billing, tech, other. "
              "Chỉ trả về nhãn.\nCâu hỏi: " + state["question"], temperature=0)
    label = out.strip().lower()
    return {"category": label if label in ("billing", "tech") else "other"}

def billing_agent(state: State):
    return {"answer": ask(state["question"], system="Bạn là nhân viên thanh toán. Trả lời ngắn gọn.")}

def tech_agent(state: State):
    return {"answer": ask(state["question"], system="Bạn là kỹ sư hỗ trợ. Trả lời từng bước.")}

def other_agent(state: State):
    return {"answer": ask(state["question"], system="Bạn là lễ tân. Hướng dẫn người dùng liên hệ đúng bộ phận.")}

g = StateGraph(State)
g.add_node("classify", classify)
g.add_node("billing_agent", billing_agent)
g.add_node("tech_agent", tech_agent)
g.add_node("other_agent", other_agent)
g.add_edge(START, "classify")
g.add_conditional_edges("classify", lambda s: s["category"], {
    "billing": "billing_agent", "tech": "tech_agent", "other": "other_agent"})
for n in ("billing_agent", "tech_agent", "other_agent"):
    g.add_edge(n, END)
app = g.compile()

if __name__ == "__main__": print(app.invoke({"question": "Tại sao tôi bị trừ tiền hai lần?"})["answer"])
