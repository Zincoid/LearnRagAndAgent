import os

from openai import OpenAI

client = OpenAI(
    api_key=os.getenv('DASHSCOPE_API_KEY'),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)

examples = {
    "是": [
        ("公司A发布季度财报，盈利增长", "财报披露，公司A利润上升"),
        ("公司B发布年报，盈利大幅增长", "财报披露，公司B更赚钱了")
    ],
    "否": [
        ("黄金价格下跌，投资者抛售", "外汇市场交易额创下新高"),
        ("央行降息，刺激经济增长", "新能源技术的创新")
    ],
}

messages = [
    {"role": "system", "content": "你是一个文本匹配员，给你两个被[]包围的句子，判断是否匹配并回答是或否，请参考如下示例："}
]

questions = [
    ("利率上市，影响房地产市场", "高利率对房地产有一定的冲击"),
    ("油价下跌", "智能城市建设趋势明显")
]

for key, values in examples.items():
    for value in values:
        messages.append({"role": "user", "content": f"句子1：[{value[0]}]，句子2：[{value[1]}]"})
        messages.append({"role": "assistant", "content": key})

for q in questions:
    response = client.chat.completions.create(
        model="qwen3-max",
        messages=messages + [{"role": "user", "content": f"句子1：[{q[0]}]，句子2：[{q[1]}]，按照示例判断是否匹配"}],
    )
    print(response.choices[0].message.content)

# 文本匹配
