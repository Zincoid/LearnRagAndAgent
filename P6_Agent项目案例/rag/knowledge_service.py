from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

from P6_Agent项目案例.util.conf_tool import chroma_conf
from P6_Agent项目案例.model.model_factory import embedding_model
from P6_Agent项目案例.util.file_tool import get_file_md5, check_file_md5, save_file_md5, get_allowed_file_paths, get_file_documents
from P6_Agent项目案例.util.log_tool import logger
from P6_Agent项目案例.util.path_tool import get_abs_path

import os


class KnowledgeService(object):
    def __init__(self):
        os.makedirs(chroma_conf["persist_directory"], exist_ok=True)
        self.chroma = Chroma(
            collection_name=chroma_conf["collection_name"],
            embedding_function=embedding_model,
            persist_directory=chroma_conf["persist_directory"],
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_conf["chunk_size"],
            chunk_overlap=chroma_conf["chunk_overlap"],
            separators=chroma_conf["separators"],
            length_function=len
        )

    def load_documents(self):
        allowed_file_paths = get_allowed_file_paths(
            get_abs_path(chroma_conf["knowledge_data_path"]),
            tuple(chroma_conf["allowed_knowledge_types"])
        )
        for file_path in allowed_file_paths:
            md5 = get_file_md5(file_path)
            if check_file_md5(md5):
                logger.warning(f"[load_documents] 该文件已存在于知识库：{file_path}")
                continue
            try:
                documents = get_file_documents(file_path)
                if not documents:
                    logger.warning(f"[load_documents] 该文件无内容：{file_path}")
                    continue
                split_documents = self.spliter.split_documents(documents)
                if not split_documents:
                    logger.warning(f"[load_documents] 没有分片内容：{file_path}")
                    continue
                self.chroma.add_documents(split_documents)
                save_file_md5(md5)
                logger.info(f"[load_documents] 文件已加载至知识库：{file_path}")
            except Exception as e:
                logger.error(f"[load_documents] 文件加载失败：{file_path} - {str(e)}", exc_info=True)


    def get_retriever(self):
        return self.chroma.as_retriever(search_kwargs={"k": chroma_conf["k"]})

# if __name__ == "__main__":
#     service = KnowledgeService()
#     retriever = service.get_retriever()
#
#     service.load_documents()
#     docs = retriever.invoke("迷路")
#     for doc in docs:
#         print(doc)
#         print("-"*20)
