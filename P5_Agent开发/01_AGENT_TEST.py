import os

from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool

@tool(description="查询天气")
def get_weather() -> str:
    return "晴 16~20摄氏度 微风"

agent = create_agent(
    model=ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max"),
    tools=[get_weather],
    system_prompt="你是一个助手"
)

res = agent.invoke({"messages": [{"role": "user", "content": "明天天气怎么样"},]})

for msg in res["messages"]:
    print(type(msg).__name__, ":", msg.content)
