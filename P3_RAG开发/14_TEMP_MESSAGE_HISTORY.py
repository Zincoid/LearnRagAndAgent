import os

from langchain_community.chat_models import ChatTongyi
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.prompt_values import ChatPromptValue
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import RunnableWithMessageHistory

def get_history(session_id):
    if session_id not in chat_history_store:
        chat_history_store[session_id] = InMemoryChatMessageHistory()
    return chat_history_store[session_id]

def print_prompt(prompt: ChatPromptValue):
    print("="*20, prompt.to_string(), "="*20, sep="\n")
    return prompt

chat_history_store = {}
# prompt_template = PromptTemplate.from_template(
#     "你需要根据对话历史回应用户问题。对话历史：{chat_history}。"
#     "用户当前输入：{input}，请给出回应。"
# )
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "你需要根据对话历史回应用户问题。对话历史："),
    MessagesPlaceholder("chat_history"),
    ("human", "用户当前输入：{input}，请给出回应。")
])
model = ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max")

base_chain = prompt_template | print_prompt | model
conversation_chain = RunnableWithMessageHistory(
    base_chain,
    get_history,
    input_messages_key="input",
    history_messages_key="chat_history"
)

if __name__ == "__main__":
    session_config = {
        "configurable": {
            "session_id": "user_001"
        }
    }
    while True:
        user_input = input("输入以对话(END退出)：")
        if user_input == "END":
            break
        for chunk in conversation_chain.stream({"input": user_input}, session_config):
            print(chunk.content, end="", flush=True)
        print()
