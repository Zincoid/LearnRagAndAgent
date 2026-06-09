import os

from langchain.agents import create_agent, AgentState
from langchain.agents.middleware import before_agent, after_agent, before_model, after_model, wrap_model_call, \
    wrap_tool_call
from langchain_community.chat_models import ChatTongyi
from langchain_core.tools import tool
from langgraph.runtime import Runtime

@tool(description="查询天气(传入城市名 返回天气信息)")
def get_weather(city: str) -> str:
    return f"{city}：晴 16~20摄氏度 微风"

"""
1. Agent执行前
2. Agent执行后
3. Model执行前
4. Model执行后
5. Tool执行中
6. Model执行中
"""

@before_agent
def log_before_agent(state: AgentState, runtime: Runtime) -> None:
    print(f"[BeforeAgent] Agent启动并附带{state['messages']}消息")

@after_agent
def log_after_agent(state: AgentState, runtime: Runtime) -> None:
    print(f"[AfterAgent] Agent结束并附带{state['messages']}消息")

@before_model
def log_before_model(state: AgentState, runtime: Runtime) -> None:
    print(f"[BeforeModel] Model调用前附带{state['messages']}消息")

@after_model
def log_after_model(state: AgentState, runtime: Runtime) -> None:
    print(f"[AfterModel] Model调用后附带{state['messages']}消息")

@wrap_tool_call
def tool_call_hook(request, handler):
    print(f"[ToolCallHook] 工具已调用：{request.tool_call['name']}({request.tool_call['args']})")
    return handler(request)

@wrap_model_call
def model_call_hook(request, handler):
    print("[ModelCallHook] 模型已调用")
    return handler(request)

agent = create_agent(
    model=ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max"),
    tools=[get_weather],
    middleware=[log_before_agent, log_after_agent, log_before_model, log_after_model, model_call_hook, tool_call_hook],
    system_prompt="你是一个助手"
)

res = agent.stream(
    {"messages": [{"role": "user", "content": "大连今天天气怎么样"},]},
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
