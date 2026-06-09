import os

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi

chat_prompt_template = ChatPromptTemplate.from_messages([
    ("system", "你是一个助手"),
    MessagesPlaceholder("history"),
    ("human", "开始讲")
])
history_data = [
    ("human", "讲个笑话"),
    ("ai", "您想要什么类型的笑话"),
    ("human", "冷笑话"),
    ("ai", "好的")
]
prompt = chat_prompt_template.invoke({"history": history_data}).to_string()
chat = ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max")
for chunk in chat.stream(prompt):
    print(chunk.content, end="", flush=True)
