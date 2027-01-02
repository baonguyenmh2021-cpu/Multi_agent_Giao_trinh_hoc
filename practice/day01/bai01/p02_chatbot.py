from examples.llm import chat, request_scope, text

def run(question):
    message = [{'role':'system','content':'Bạn là gia sư AI. Giải thích dễ hiểu'}, {'role':'user','content':question}]
    return text(chat(message))

if __name__ == '__main__':
    while True:
        question = input("Bạn: ").strip()

        # kiểm tra điều kiện thoát
        if question.lower() in ['exit', 'quit', 'q']:
            print("Thoát chương trình.")
            break
        # kiểm tra câu hỏi trống
        if not question:
            print("Vui lòng nhập câu hỏi.")
            continue

        # Gọi hàm run để nhận câu trả lời từ AI
        with request_scope() as usage:
            answer = run(question)

            print("AI:", answer)
            print("Usage:", usage)
            