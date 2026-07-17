from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    API_KEY = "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"

response = client.chat.completions.create(
    model="tencent/hy3:free",
    messages=[
        {"role": "user", "content": "What is Python?"}
    ]
)

print(response.choices[0].message.content)