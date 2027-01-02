
from examples.llm import chat, request_scope, text
import time


# 1. SYSTEM PROMPT
SYSTEM_PROMPT = {
    "role": "system",
    "content": "Bạn là gia sư AI. Giải thích dễ hiểu, thân thiện và có ví dụ."
}


# 2. KHỞI TẠO THỐNG KÊ SESSION
stats = {
    "requests": 0,
    "input_tokens": 0,
    "output_tokens": 0,
    "total_latency": 0.0
}


# 3. HÀM GỌI LLM
def run(messages):
    return text(chat(messages))


# 4. HÀM HIỂN THỊ THỐNG KÊ SESSION
def show_stats(stats):

    print("\n========== SESSION STATISTICS ==========")

    avg_latency = (
        stats["total_latency"] / stats["requests"]
        if stats["requests"] > 0 else 0
    )

    total_tokens = (
        stats["input_tokens"] + stats["output_tokens"]
    )

    print(f"Total Requests : {stats['requests']}")
    print(f"Input Tokens   : {stats['input_tokens']}")
    print(f"Output Tokens  : {stats['output_tokens']}")
    print(f"Total Tokens   : {total_tokens}")
    print(f"Total Latency  : {stats['total_latency']:.2f}s")
    print(f"Avg Latency    : {avg_latency:.2f}s")

    print("========================================")


# 5. CHƯƠNG TRÌNH CHÍNH
if __name__ == "__main__":

    messages = [SYSTEM_PROMPT.copy()]

    print("=== AI CHATBOT MONITORING ===")
    print("Nhập 'stats' để xem thống kê.")
    print("Nhập 'clear' để xóa lịch sử hội thoại.")
    print("Nhập 'exit' để thoát.")

    while True:

        question = input("\nBạn: ").strip()

        # EXIT
        if question.lower() == "exit":
            print("\nĐang kết thúc chương trình...")
            show_stats(stats)
            break

        # STATS
        if question.lower() == "stats":
            show_stats(stats)
            continue

        # CLEAR HISTORY
        if question.lower() == "clear":
            messages = [SYSTEM_PROMPT.copy()]
            print("Đã xóa lịch sử hội thoại!")
            continue

        if not question:
            continue

        # LƯU CÂU HỎI
        messages.append({
            "role": "user",
            "content": question
        })

        try:

            # BẮT ĐẦU ĐO LATENCY
            start = time.perf_counter()

            with request_scope() as usage:
                answer = run(messages)

            end = time.perf_counter()

            latency = end - start

            # LẤY TOKEN USAGE
            input_tokens = usage.get("prompt", 0)
            output_tokens = usage.get("completion", 0)

            total_tokens = input_tokens + output_tokens

            # CẬP NHẬT SESSION STATISTICS
            stats["requests"] += 1
            stats["input_tokens"] += input_tokens
            stats["output_tokens"] += output_tokens
            stats["total_latency"] += latency

            # LƯU CÂU TRẢ LỜI
            messages.append({
                "role": "assistant",
                "content": answer
            })

            # HIỂN THỊ AI
            print("\nAI:", answer)

            # HIỂN THỊ REQUEST STATISTICS
            print("\n========== REQUEST STATISTICS ==========")
            print(f"Input Tokens  : {input_tokens}")
            print(f"Output Tokens : {output_tokens}")
            print(f"Total Tokens  : {total_tokens}")
            print(f"Latency       : {latency:.2f}s")
            print("========================================")

        except Exception as e:

            # XÓA CÂU HỎI NẾU REQUEST THẤT BẠI
            messages.pop()

            print("\nLỗi:", e)
