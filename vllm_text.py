from openai import OpenAI

client = OpenAI(
    api_key='EMPTY',
    base_url='http://127.0.0.1:8000/v1'
)

response = client.chat.completions.create(
    model = "Qwen/Qwen2.5-1.5B-Instruct",
    messages=[{
        "role":"user",
        "content": "Giải thích về Machine Learning bằng tiếng Việt"
    }],
    temperature=0.2
)

print(response.choices[0].message.content)