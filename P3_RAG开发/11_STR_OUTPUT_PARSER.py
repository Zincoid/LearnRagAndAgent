import os

from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate

prompt_template = PromptTemplate.from_template(
    "我的朋友姓{lastname}，刚生了一个{gender}孩子，帮忙起一个名字，简单回答"
)
model = ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max")
str_parser = StrOutputParser()  # AIMessage -> str

chain = prompt_template | model | str_parser | model | str_parser
print(chain.invoke({"lastname": "张", "gender": "女"}))
