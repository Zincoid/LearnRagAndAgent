import json
import os

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv('DASHSCOPE_API_KEY'),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

schema = ['日期', '访问量']

examples = [
    {
        "content": "2026/03/01的访问量是100",
        "answers": {
            "日期": "2026/03/01",
            "访问量": 100
        }
    },
    {
        "content": "2026/03/02的访问量是200",
        "answers": {
            "日期": "2026/03/02",
            "访问量": 200
        }
    }
]

messages = [
    {"role": "system", "content": "你是一个信息抽取员，将文本中的信息提取出来，按JSON字符串格式输出，若某些信息不存在用null代替"}
]

questions = [
    "2026/03/30的访问量是400",
    "2026/03/31的访问量是500",
    "访问量是600",
    "2026/04/01",
]

for example in examples:
    messages.append({"role": "user", "content": example["content"]})
    messages.append({"role": "assistant", "content": json.dumps(example["answers"], ensure_ascii=False)})

for q in questions:
    response = client.chat.completions.create(
        model="qwen3-max",
        messages=messages + [{"role": "user", "content": f"按照示例提取该文本的信息: {q}"}],
    )
    res_dict = json.loads(response.choices[0].message.content)
    print(res_dict)

# 信息抽取
