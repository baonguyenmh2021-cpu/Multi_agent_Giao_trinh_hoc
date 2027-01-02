import os
from dotenv import load_dotenv
from litellm import completion

load_dotenv()

MODEL = os.getenv("MODEL")

job_description = """
Công ty ABC tuyển Backend Developer.
Yêu cầu 2 năm kinh nghiệm.
Kỹ năng: Python, FastAPI và Docker.
"""

response = completion(
    model=MODEL,
    messages=[
        {
            "role": "system",
            "content": "Bạn là chuyên gia phân tích tuyển dụng."
        },
        {
            "role": "user",
            "content": f"Hãy phân tích tin tuyển dụng sau: {job_description}"
        }
    ],
    temperature=0
)

raw = response.choices[0].message.content

print("=== RAW OUTPUT ===")
print(raw)

print("\n=== DATA TYPE ===")
print(type(raw))

print("\n=== USAGE ===")
print(response.usage)