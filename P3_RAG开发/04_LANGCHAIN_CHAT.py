import os

from langchain_community.chat_models.tongyi import ChatTongyi
# from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

model = ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max")
# messages = [
#     SystemMessage(content="你是一个冷笑话大师"),
#     HumanMessage(content="讲个笑话")
# ]
messages = [
    # (Role, Content) - Role: system/human/ai
    ("system", "你是一个冷笑话大师"),
    ("human", "讲个笑话")
]
for chunk in model.stream(input=messages):
    print(chunk.content, end="", flush=True)

# from langchain_ollama import ChatOllama
# from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
#
# chat = ChatOllama(model="qwen3:4b")
# messages = [
#     SystemMessage(content="你是一个冷笑话大师"),
#     HumanMessage(content="讲个笑话")
# ]
# for chunk in chat.stream(input=messages):
#     print(chunk.content, end="", flush=True)
