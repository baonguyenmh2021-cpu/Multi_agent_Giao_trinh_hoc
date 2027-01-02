
from examples.llm import chat, text

ROLES = {
    "1": ("Teacher", "Bạn là giáo viên. Giải thích dễ hiểu, có ví dụ minh họa."),
    "2": ("Developer", "Bạn là chuyên gia lập trình. Giải thích kỹ thuật, đưa code khi cần."),
    "3": ("Researcher", "Bạn là nhà nghiên cứu khoa học. Phân tích chuyên sâu, có lập luận và dẫn chứng."),
    "4": ("Reviewer", "Bạn là chuyên gia phản biện. Đánh giá khách quan, chỉ ra ưu điểm, hạn chế và đề xuất cải tiến.")
}


def run(question, system_prompt):
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}
    ]

    return text(chat(messages))


def main():
    print("=== AI ROLE CHATBOT ===")

    while True:
        print("\n1. Teacher")
        print("2. Developer")
        print("3. Researcher")
        print("4. Reviewer")
        print("5. Exit")

        choice = input("\nChọn vai trò: ")

        if choice == "5":
            print("Tạm biệt!")
            break

        if choice not in ROLES:
            print("Lựa chọn không hợp lệ!")
            continue

        role_name, system_prompt = ROLES[choice]

        print(f"\nĐã chọn: {role_name}")
        print("Nhập 'exit' để quay lại menu.")

        while True:
            question = input("\nBạn: ")

            if question.lower() == "exit":
                break

            if not question.strip():
                continue

            try:
                answer = run(question, system_prompt)
                print(f"\nAI: {answer}")
            except Exception as e:
                print(f"Lỗi: {e}")


if __name__ == "__main__":
    main()
