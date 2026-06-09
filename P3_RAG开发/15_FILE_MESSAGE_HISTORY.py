import json
import os
from collections.abc import Sequence

from langchain_core.messages import messages_from_dict, message_to_dict, BaseMessage
from langchain_community.chat_models import ChatTongyi
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables.history import BaseChatMessageHistory, RunnableWithMessageHistory

class FileChatMessageHistory(BaseChatMessageHistory):
    def __init__(self, storage_path: str, session_id: str):
        self.storage_path = storage_path
        self.session_id = session_id

    @property
    def messages(self) -> list[BaseMessage]:
        try:
            with open(
                os.path.join(self.storage_path, self.session_id),
                "r",
                encoding="utf-8",
            ) as f:
                messages_data = json.load(f)
            return messages_from_dict(messages_data)
        except FileNotFoundError:
            return []

    def add_messages(self, messages: Sequence[BaseMessage]) -> None:
        all_messages = list(self.messages)  # Existing messages
        all_messages.extend(messages)  # Add new messages

        serialized = [message_to_dict(message) for message in all_messages]
        file_path = os.path.join(self.storage_path, self.session_id)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(serialized, f)

    def clear(self) -> None:
        file_path = os.path.join(self.storage_path, self.session_id)
        os.makedirs(os.path.dirname(file_path), exist_ok=True)
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump([], f)



def get_history(session_id):
    return FileChatMessageHistory("./chat_history", session_id)

def print_prompt(prompt: PromptTemplate):
    print("="*20, prompt.to_string(), "="*20, sep="\n")
    return prompt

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
