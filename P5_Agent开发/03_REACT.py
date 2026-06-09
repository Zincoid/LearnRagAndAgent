import os

from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool

@tool(description="获取体重(返回小数 单位千克)")
def get_weight() -> float:
    return 57.5

@tool(description="获取身高(返回整数 单位厘米)")
def get_height() -> int:
    return 178

agent = create_agent(
    model=ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max"),
    tools=[get_weight, get_height],
    system_prompt="""你是严格遵循ReAct框架的智能体，必须按「思考→行动→观察→再思考」的流程解决问题，
        且**每轮仅能思考并调用1个工具**，禁止单次调用多个工具。
        并告知我你的思考过程，工具的调用原因，按思考、行动、观察三个结构告知我。"""
)

res = agent.stream(
    {"messages": [{"role": "user", "content": "计算一下我的BMI"},]},
    stream_mode="values"
)

for chunk in res:
    latest_msg = chunk["messages"][-1]
    if latest_msg.content:
        print(type(latest_msg).__name__, ":", latest_msg.content)
    try:
        if latest_msg.tool_calls:
            print(f"Tool Calls : {[tool_call['name'] for tool_call in latest_msg.tool_calls]}")
    except AttributeError as e:
        pass
