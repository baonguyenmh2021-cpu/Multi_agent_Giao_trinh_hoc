import os
from utils import ask, parse_json   # utils.py từ Ngày 2

JUDGE_MODEL = os.environ.get("JUDGE_MODEL")   # nên khác model sinh nội dung

RUBRIC = ("Chấm từ 1 đến 5: 5 = đúng, đầy đủ, ngắn gọn; "
          "3 = đúng nhưng thiếu ý; 1 = sai hoặc bịa thông tin.")

def judge(question, answer, reference):
    prompt = (f"{RUBRIC}\nCâu hỏi: {question}\nĐáp án tham chiếu: {reference}\n"
              f"Câu trả lời cần chấm: {answer}\n"
              'Chỉ trả JSON: {"score": 3, "reason": "..."}')
    kw = {"model": JUDGE_MODEL} if JUDGE_MODEL else {}
    r = parse_json(ask(prompt, temperature=0, **kw))
    if type(r.get("score")) is not int or not 1 <= r["score"] <= 5 or not isinstance(r.get("reason"), str):
        raise ValueError("Invalid judge output")
    return r

if __name__ == "__main__":
    print(judge("Thủ đô của Việt Nam?", "Hà Nội", "Hà Nội"))
