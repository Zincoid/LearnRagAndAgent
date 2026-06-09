import os

from langchain_community.chat_models import ChatTongyi
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.vectorstores import InMemoryVectorStore

def print_prompt(prompt: ChatPromptTemplate):
    print("="*20, prompt.to_string(), "="*20, sep="\n")
    return prompt

def format_docs(docs: list[Document]):
    if not docs:
        return "无相关资料"
    return "[" + ",".join(doc.page_content for doc in docs) + "]"

model = ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max")
vector_store = InMemoryVectorStore(embedding=DashScopeEmbeddings(dashscope_api_key=os.getenv('DASHSCOPE_API_KEY'), model="text-embedding-v4"))
retriever = vector_store.as_retriever(search_kwargs={"k": 1})
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "以提供的参考资料为主简洁回复用户，参考资料：{reference}。"),
    ("human", "用户询问：{input}")
])

chain = ({"input": RunnablePassthrough(), "reference": retriever | format_docs}
         | prompt_template | print_prompt | model | StrOutputParser())

vector_store.add_texts([
    "羽鹤是沙子",
    "瓜皮是亚比长发男",
    "蝎子是办事大王"
])

user_input = "羽鹤是什么？"
for chunk in chain.stream(user_input):
    print(chunk, end="", flush=True)
