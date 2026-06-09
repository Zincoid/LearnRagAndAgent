import os

from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

prompt_template_1 = PromptTemplate.from_template(
    "我的朋友姓{lastname}，刚生了一个{gender}孩子，请起名，仅生成一个名字，不要额外信息。"
)
prompt_template_2 = PromptTemplate.from_template(
    "姓名{name}，请解析其含义。"
)
model = ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max")
str_parser = StrOutputParser()
my_parser = RunnableLambda(lambda ai_msg: {"name": ai_msg.content})

# chain = prompt_template_1 | model | (lambda ai_msg: {"name": ai_msg.content}) | prompt_template_2 | model | str_parser
chain = prompt_template_1 | model | my_parser | prompt_template_2 | model | str_parser
for chunk in chain.stream({"lastname": "张", "gender": "女"}):
    print(chunk, end="", flush=True)
