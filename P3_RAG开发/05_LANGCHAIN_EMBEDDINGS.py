import os

from langchain_community.embeddings import DashScopeEmbeddings

# 默认 text-embedding-v1 模型
model = DashScopeEmbeddings(dashscope_api_key=os.getenv('DASHSCOPE_API_KEY'))
print(model.embed_query("我喜欢你"))
print(model.embed_documents(['我喜欢你', '我爱你', '吃什么']))

# from langchain_ollama.embeddings import OllamaEmbeddings
#
# model = OllamaEmbeddings(model="qwen3-embeddings:0.6b")
# print(model.embed_query("我喜欢你"))
# print(model.embed_documents(['我喜欢你', '我爱你', '吃什么']))
