import os

from langchain_core.output_parsers import StrOutputParser, JsonOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate

prompt_template_1 = PromptTemplate.from_template(
    "我的朋友姓{lastname}，刚生了一个{gender}孩子，请起一个名字，并封装到JSON格式返回。"
    "要求key是name，value是名字。"
)
prompt_template_2 = PromptTemplate.from_template(
    "姓名{name}，请解析其含义。"
)
model = ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max")
str_parser = StrOutputParser()
json_parser = JsonOutputParser()  # AIMessage -> dict

chain = prompt_template_1 | model | json_parser | prompt_template_2 | model | str_parser
for chunk in chain.stream({"lastname": "张", "gender": "女"}):
    print(chunk, end="", flush=True)
