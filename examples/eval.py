import math, time, json
from llm import usage_snapshot
from bai10 import app  # nhớ đặt demo bai10 dưới if __name__ guard

TESTS = [
    {"input": "Tại sao tôi bị trừ tiền hai lần?", "expected": "billing"},
    {"input": "App báo lỗi 500 khi đăng nhập", "expected": "tech"},
    # Bổ sung case có nhãn do người chấm xác định.
]

def run_system(question):
    return app.invoke({"question": question})["category"]

def evaluate(tests, price_in=None, price_out=None):
    if not tests: raise ValueError("Bộ test rỗng")
    before = usage_snapshot()
    rows = []
    for t in tests:
        start = time.perf_counter()
        try:
            out = run_system(t["input"])
            passed = out.strip().lower() == t["expected"].lower()
            error = None
        except Exception as e:
            out, passed, error = None, False, type(e).__name__
        rows.append(dict(input=t["input"], expected=t["expected"],
                         output=out, ok=passed, error=error,
                         sec=time.perf_counter()-start))
    times = sorted(r["sec"] for r in rows)
    n = len(rows); ok = sum(r["ok"] for r in rows)
    after = usage_snapshot()
    usage = {k: after[k]-before[k] for k in before}
    cost = None if None in (price_in, price_out) or usage["unknown_calls"] else (
        usage["prompt"]*price_in+usage["completion"]*price_out)/1e6
    print("Accuracy", ok/n, "Mean", sum(times)/n, "p95", times[math.ceil(.95*n)-1])
    print("Usage", usage, "cost (USD)", cost)
    with open("eval_results.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, ensure_ascii=False, indent=2)
    return rows
if __name__ == "__main__":
    from llm import request_scope
    with request_scope(): evaluate(TESTS)
