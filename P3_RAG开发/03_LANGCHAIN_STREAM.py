import os

from langchain_community.llms.tongyi import Tongyi

model = Tongyi(api_key=os.getenv('DASHSCOPE_API_KEY'), model="qwen-max")
res = model.stream(input="你是谁？")
for chunk in res:
    print(chunk, end="", flush=True)

# from langchain_ollama import OllamaLLM
#
# model = OllamaLLM(model="qwen3:4b")
# res = model.stream(input="你是谁？")
# for chunk in res:
#     print(chunk, end="", flush=True)
