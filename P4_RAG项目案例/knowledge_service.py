from langchain_community.embeddings import DashScopeEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from datetime import datetime

import configuration as conf
import hashlib
import os


def check_md5(md5: str):
    if not os.path.exists(conf.md5_path):
        open(conf.md5_path, 'w', encoding='utf-8').close()
        return False
    for line in open(conf.md5_path, 'r', encoding='utf-8').readlines():
        if md5 == line.strip():
            return True
    return False

def save_md5(md5: str):
    with open(conf.md5_path, 'a', encoding='utf-8') as f:
        f.write(md5 + '\n')

def get_md5(input_str: str, encoding='utf-8'):
    str_bytes = input_str.encode(encoding)
    return hashlib.md5(str_bytes).hexdigest()


class KnowledgeService(object):
    def __init__(self):
        os.makedirs(conf.persist_directory, exist_ok=True)
        self.chroma = Chroma(
            collection_name=conf.collection_name,
            embedding_function=DashScopeEmbeddings(
                dashscope_api_key=conf.embedding_api_key,
                model=conf.embedding_model
            ),
            persist_directory=conf.persist_directory
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=conf.chunk_size,
            chunk_overlap=conf.chunk_overlap,
            separators=conf.separators,
            length_function=len
        )

    def add_knowledge(self, filename, data: str):
        md5 = get_md5(data)
        if check_md5(md5):
            return False
        if len(data) > conf.split_lower_bound:
            split_chunks = self.spliter.split_text(data)
        else:
            split_chunks = [data]
        metadata = {
            "source": filename,
            "create_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "operator": conf.operator,
        }
        self.chroma.add_texts(split_chunks, metadatas=[metadata for _ in split_chunks])
        save_md5(md5)
        return True

    def get_retriever(self):
        return self.chroma.as_retriever(search_kwargs={"k": conf.k})


# if __name__ == '__main__':
#     service = KnowledgeService()
#     retriever = service.get_retriever()
#     print(service.add_knowledge("test.txt", "Zincoid is my nickname."))
#     print(retriever.invoke("身高1米78体重115斤的尺码推荐"))
