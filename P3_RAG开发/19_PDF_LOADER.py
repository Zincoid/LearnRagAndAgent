from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(
    file_path="./data/text.pdf",
    mode="page",
    # password="password"
)

i = 0
for doc in loader.lazy_load():
    i += 1
    print("="*20, i, "="*20)
    print(doc)
