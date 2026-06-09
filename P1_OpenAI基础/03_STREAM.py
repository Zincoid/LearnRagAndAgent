import os

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv('DASHSCOPE_API_KEY'),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

response = client.chat.completions.create(
    model="qwen3-max",
    messages=[
        {"role": "system", "content": "你是一个Python编程专家，并且回答很详细"},
        {"role": "assistant", "content": "你想要问什么？"},
        {"role": "user", "content": "使用Python输出1-10的数字，给出代码"},
    ],
    stream=True
)

for chunk in response:
    print(
        chunk.choices[0].delta.content,
        end=" ",  # 段间分隔
        flush=True  # 立即刷新缓冲区
    )
