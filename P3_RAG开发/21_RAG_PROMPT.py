import os

from langchain_community.chat_models import ChatTongyi
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.vectorstores import InMemoryVectorStore

def print_prompt(prompt: ChatPromptTemplate):
    print("="*20, prompt.to_string(), "="*20, sep="\n")
    return prompt

model = ChatTongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen3-max")
vector_store = InMemoryVectorStore(embedding=DashScopeEmbeddings(dashscope_api_key=os.getenv('DASHSCOPE_API_KEY'), model="text-embedding-v4"))
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "以提供的参考资料为主简洁回复用户，参考资料：{reference}。"),
    ("human", "用户询问：{input}")
])

chain = prompt_template | print_prompt | model | StrOutputParser()

vector_store.add_texts([
    "羽鹤是沙子",
    "瓜皮是亚比长发男",
    "蝎子是办事大王"
])

user_input = "羽鹤是什么？"
docs = vector_store.similarity_search(user_input, 1)
reference = "[" + ",".join(doc.page_content for doc in docs) + "]"
for chunk in chain.stream({"reference": reference, "input": user_input}):
    print(chunk, end="", flush=True)
