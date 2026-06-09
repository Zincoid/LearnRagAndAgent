import os

from langchain_community.llms.tongyi import Tongyi

model = Tongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen-max")
res = model.invoke(input="你是谁？")
print(res)

# from langchain_ollama import OllamaLLM
#
# model = OllamaLLM(base_url="http://172.23.80.1:11434", model="qwen3:4b")
# res = model.invoke(input="你是谁？")
# print(res)
