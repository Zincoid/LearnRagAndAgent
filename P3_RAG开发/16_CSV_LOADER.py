from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(
    file_path="./data/stus.csv",
    csv_args={
        "delimiter": ",",
        "quotechar": '"',
        # "fieldnames": ['A', 'B', 'C', 'D']
    },
    encoding="utf-8",
)

# documents = loader.load()
# for document in documents:
#     print(type(document), document)

documents = loader.lazy_load()
for document in documents:
    print(type(document), document)
