import os

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv('DASHSCOPE_API_KEY'),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

response = client.chat.completions.create(
    model="qwen3-max",
    messages=[
        {"role": "system", "content": "你是一个Python编程专家，并且不说废话简单回答"},
        {"role": "user", "content": "你想要问什么？"},
        {"role": "assistant", "content": "使用Python输出1-10的数字，给出代码"},
    ]
)

print(response.choices[0].message.content)
