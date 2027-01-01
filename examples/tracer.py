import time, json, functools

def trace(name):
    def deco(fn):
        @functools.wraps(fn)
        def wrapper(*a, **kw):
            t0, err = time.perf_counter(), None
            try:
                return fn(*a, **kw)
            except Exception as e:
                err = type(e).__name__
                raise
            finally:
                rec = {"step": name, "sec": round(time.perf_counter() - t0, 2), "error": err}
                with open("trace.jsonl", "a", encoding="utf-8") as f:
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
        return wrapper
    return deco

# Cách dùng: gắn lên các node của LangGraph
# @trace("make_outline")
# def make_outline(state): ...
