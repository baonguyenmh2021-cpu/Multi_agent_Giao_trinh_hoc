
from examples.llm import chat, request_scope, text


# 1. Khởi tạo System Prompt
SYSTEM_PROMPT = {
    "role": "system",
    "content": "Bạn là gia sư AI. Giải thích dễ hiểu, thân thiện và có ví dụ."
}


# 2. Hàm gọi LLM
def run(messages):
    return text(chat(messages))


# 3. Chương trình chính
if __name__ == "__main__":

    # Khởi tạo lịch sử hội thoại
    messages = [SYSTEM_PROMPT.copy()]

    print("=== P04: CHATBOT CONVERSATION HISTORY ===")
    print("Nhập 'clear' để xóa lịch sử.")
    print("Nhập 'exit' để thoát.")

    while True:

        # Nhập câu hỏi
        question = input("\nBạn: ").strip()

        # Thoát chương trình
        if question.lower() == "exit":
            print("Đã kết thúc chương trình!")
            break

        # Xóa lịch sử hội thoại
        if question.lower() == "clear":
            messages = [SYSTEM_PROMPT.copy()]
            print("Đã xóa lịch sử hội thoại!")
            continue

        # Bỏ qua câu hỏi trống
        if not question:
            continue

        # Lưu câu hỏi vào lịch sử
        messages.append({
            "role": "user",
            "content": question
        })

        try:
            # Gọi LLM và theo dõi Usage
            with request_scope() as usage:
                answer = run(messages)

            # Lưu câu trả lời AI
            messages.append({
                "role": "assistant",
                "content": answer
            })

            # Hiển thị kết quả
            print("\nAI:", answer)
            print("Usage:", usage)

        except Exception as e:
            # Xóa câu hỏi chưa được trả lời khỏi lịch sử
            messages.pop()
            print("Lỗi:", e)
