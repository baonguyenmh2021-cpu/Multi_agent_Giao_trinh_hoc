from examples.llm import chat, request_scope, text

def run(question):
    message = [{'role':'system','content':'Bạn là gia sư AI. Giải thích dễ hiểu'}, {'role':'user','content':question}]
    return text(chat(message))

if __name__ == '__main__':
    with request_scope() as usage:
        question = input("Bạn:")
        answer = run(question)

        print("AI:", answer)
        print("Usage:", usage)