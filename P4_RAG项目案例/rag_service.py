from langchain_community.chat_models import ChatTongyi
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough, RunnableWithMessageHistory, RunnableLambda

from history_service import get_history
from knowledge_service import KnowledgeService
import configuration as conf


def print_prompt(prompt: ChatPromptTemplate):
    print("="*20, prompt.to_string(), "="*20, sep="\n")
    return prompt

def format_docs(docs: list[Document]):
    if not docs:
        return "无相关资料"
    return "[" + "".join(f"(文档片段：{doc.page_content}，文档元数据：{doc.metadata})" for doc in docs) + "]"

def format_retriever(value: dict):
    return value["input"]

def format_prompt(value: dict):
    return {
        "input": value["input"]["input"],
        "reference": value["reference"],
        "history": value["input"]["history"]
    }


class RagService:
    def __init__(self):
        self.knowledge_service = KnowledgeService()
        self.prompt_template = ChatPromptTemplate.from_messages([
            ("system", "以提供的参考资料为主简洁且专业地回答用户问题。参考资料：{reference}"),
            ("system", "对话历史如下："),
            MessagesPlaceholder("history"),
            ("human", "用户消息：{input}。请回复。")
        ])
        self.chat_model = ChatTongyi(api_key=conf.chat_api_key, model=conf.chat_model)
        self.chain = self.__init_chain__()

    def __init_chain__(self):
        retriever = self.knowledge_service.get_retriever()
        base_chain = (
                {"input": RunnablePassthrough(), "reference": RunnableLambda(format_retriever) | retriever | format_docs}
                | RunnableLambda(format_prompt) | self.prompt_template | print_prompt | self.chat_model | StrOutputParser()
        )
        conversation_chain = RunnableWithMessageHistory(
            base_chain,
            get_history,
            input_messages_key="input",
            history_messages_key="history"
        )
        return conversation_chain

# if __name__ == "__main__":
#     conversation_chain = RagService().chain
#     while True:
#         user_input = input("输入以对话(END退出)：")
#         if user_input == "END":
#             break
#         for chunk in conversation_chain.stream({"input": user_input}, conf.session_conf):
#             print(chunk, end="", flush=True)
#         print()
