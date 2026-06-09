import os

from langchain_core.prompts import PromptTemplate
from langchain_community.llms.tongyi import Tongyi

model = Tongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen-max")
prompt_template = PromptTemplate.from_template(
    "我的朋友姓{lastname}，刚生了一个{gender}孩子，帮忙起一个名字，简单回答"
)

# prompt = template.format(lastname="张", gender="女")
prompt = prompt_template.invoke(input={"lastname": "张", "gender": "女"}).to_string()
res = model.invoke(input=prompt)
print(res)

# chain = template | model
# res = chain.invoke(input={"lastname": "张", "gender": "女"})
# print(res)

# Zero-Shot
