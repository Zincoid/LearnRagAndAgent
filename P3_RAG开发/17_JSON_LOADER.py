from langchain_community.document_loaders import JSONLoader

# loader = JSONLoader(
#     file_path="./data/stu.json",
#     jq_schema=".other.addr",
#     text_content=True,  # 抽取是否为字符串
#     json_lines=False  # 是否为JsonLines文件
# )

# loader = JSONLoader(
#     file_path="./data/stus.json",
#     jq_schema=".[].name",
#     text_content=False,  # 抽取是否为字符串
#     json_lines=False  # 是否为JsonLines文件
# )

loader = JSONLoader(
    file_path="./data/stus_lines.jsonl",
    jq_schema=".name",
    text_content=True,  # 抽取是否为字符串
    json_lines=True  # 是否为JsonLines文件
)

document = loader.load()
print(document)
