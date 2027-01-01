from llm import chat, request_scope, text

def run(question='Agent AI là gì?'):
    messages=[{'role':'system','content':'Bạn là gia sư. Trả lời tối đa 3 câu.'}, {'role':'user','content':question}]
    return text(chat(messages, temperature=0))

if __name__=='__main__':
    with request_scope() as usage:
        print(run()); print('Usage:',usage)
