
from examples.llm import chat, request_scope, text


messages = [
    {
        "role": "system",
        "content": "Bạn là chuyên gia sáng tạo tên thương hiệu."
    },
    {
        "role": "user",
        "content": "Hãy đặt 3 tên sáng tạo cho một quán cà phê."
    }
]

temperatures = [0, 1.0]

for temperature in temperatures:
    print("\n" + "=" * 50)
    print(f"TEMPERATURE = {temperature}")
    print("=" * 50)

    for i in range(3):
        response = chat(
            messages,
            temperature=temperature
        )

        result = response.choices[0].message.content

        print(f"\nLần {i + 1}:")
        print(result)
