import os

from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate
from langchain_community.llms.tongyi import Tongyi

model = Tongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen-max")
example_template = PromptTemplate.from_template(
    "单词：{word}，反义词：{antonym}"
)
example_data = [
    {"word": "大", "antonym": "小"},
    {"word": "上", "antonym": "下"}
]
few_shot_prompt_template = FewShotPromptTemplate(
    example_prompt=example_template,
    examples=example_data,
    prefix="给出给定词的反义词，有如下示例：",
    suffix="基于示例告诉我：{input}的反义词是？",
    input_variables=['input']  # 声明前后缀中的注入变量名
)
prompt = few_shot_prompt_template.invoke(input={"input": "左"}).to_string()
res = model.invoke(prompt)
print(res)

# Few-Shot
