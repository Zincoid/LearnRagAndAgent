from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

from P6_Agent项目案例.model.model_factory import chat_model
from P6_Agent项目案例.rag.knowledge_service import KnowledgeService
from P6_Agent项目案例.util.prompt_tool import load_rag_prompt


def print_prompt(prompt: PromptTemplate):
    print("="*20, prompt.to_string(), "="*20, sep="\n")
    return prompt

class RagSummarizeService:
    def __init__(self):
        self.knowledge_service = KnowledgeService()
        self.prompt_template = PromptTemplate.from_template(load_rag_prompt())
        self.chat_model = chat_model
        self.chain = self.__init_chain__()

    def __init_chain__(self):
        return self.prompt_template | print_prompt | self.chat_model | StrOutputParser()

    def retriever_docs(self, query: str) -> list[Document]:
        return self.knowledge_service.get_retriever().invoke(query)

    def rag_summarize(self, query: str) -> str:
        docs = self.retriever_docs(query)
        reference = ""
        counter = 0
        for doc in docs:
            counter += 1
            reference += f"[参考资料{counter}] 内容: {doc.page_content} | 元数据: {doc.metadata}\n"
        return self.chain.invoke({"input": query, "reference": reference})

# if __name__ == "__main__":
#     service = RagSummarizeService()
#     print(service.rag_summarize("小户型适合哪些扫地机器人"))
