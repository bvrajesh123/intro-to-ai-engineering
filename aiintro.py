import os
from openai import OpenAI

client = OpenAI(
    base_url="https://router.huggingface.co/v1",
    api_key=os.environ["HF_TOKEN"],
)

messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant that explains things in language a 10-year-old can understand. Your answers are always less than 100 words",
        },
        {
            "role": "user",
            "content": "what are the latest updates in hyderabad today?"
        }
    ]

response = client.chat.completions.create(
    model="moonshotai/Kimi-K2-Instruct-0905",
    messages=messages
)

print(response.choices[0].message.content)