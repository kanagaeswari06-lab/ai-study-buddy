from openai import OpenAI

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    API_KEY = os.environ.get("OPENROUTER_API_KEY")

response = client.chat.completions.create(
    model="tencent/hy3:free",
    messages=[
        {"role": "user", "content": "What is Python?"}
    ]
)

print(response.choices[0].message.content)