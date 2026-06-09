import os

from langchain_community.document_loaders import CSVLoader
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_chroma import Chroma

# vector_store = InMemoryVectorStore(embedding=DashScopeEmbeddings(dashscope_api_key=os.getenv('DASHSCOPE_API_KEY')))
vector_store = Chroma(
    collection_name="test_collection",
    embedding_function=DashScopeEmbeddings(dashscope_api_key=os.getenv('DASHSCOPE_API_KEY')),
    persist_directory="/mnt/y/Data/Chroma"  # ./chroma_db
)

# loader = CSVLoader(
#     file_path="./data/stus.csv",
#     encoding="utf-8",
#     source_column="id"
# )
# documents = loader.load()
#
# vector_store.add_documents(
#     documents=documents,
#     ids=["USER_" + str(i) for i in range(len(documents))],
# )
# vector_store.delete(["USER_1"])

results = vector_store.similarity_search(
    query="RA",
    k=3,
    filter={"source": "0"}
)
for result in results:
    print(result)
    print("=" * 20)
