import os

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv('DASHSCOPE_API_KEY'),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

types = ['积极', '消极', '无偏好']

examples = {
    "积极": "这个游戏很好玩，我很喜欢",
    "消极": "什么垃圾游戏"
}

messages = [
    {"role": "system", "content": "你是一个情感分析专家，将文本分类为['积极', '消极', '无偏好']，请参考如下示例："}
]

questions = [
    "非常好游戏",
    "做的就是史",
    "还行吧"
]

for key, value in examples.items():
    messages.append({"role": "user", "content": value})
    messages.append({"role": "assistant", "content": key})

for q in questions:
    response = client.chat.completions.create(
        model="qwen3-max",
        messages=messages + [{"role": "user", "content": f"按照示例回答该文本的类别: {q}"}],
    )
    print(response.choices[0].message.content)

# 文本分类
