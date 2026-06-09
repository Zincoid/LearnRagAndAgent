import os

from langchain.agents import create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool

@tool(description="查询股票价格(传入股票名称 返回字符串信息)")
def get_price(name: str) -> str:
    return f"股票{name}的价格是10元"

@tool(description="查询股票信息(传入股票名称 返回字符串信息)")
def get_info(name: str) -> str:
    return f"股票{name}：一家专注于IT教育的A股上市公司"

agent = create_agent(
    model=ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max"),
    tools=[get_price, get_info],
    system_prompt="你是一个助手，可以调用工具回答问题，回复时请告知思考/工具调用过程"
)

res = agent.stream(
    {"messages": [{"role": "user", "content": "传智教育股价多少，并介绍一下"},]},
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
