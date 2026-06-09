import hashlib
import os

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document

from P6_Agent项目案例.util.conf_tool import chroma_conf
from P6_Agent项目案例.util.path_tool import get_abs_path
from P6_Agent项目案例.util.log_tool import logger


def get_file_md5(file_path: str) -> str:
    if not os.path.exists(file_path):
        logger.error(f"[get_file_md5] 文件不存在：{file_path}")
        raise FileNotFoundError(file_path)
    if not os.path.isfile(file_path):
        logger.error(f"[get_file_md5] 不是文件：{file_path}")
        raise FileNotFoundError(file_path)
    md5 = hashlib.md5()
    chunk_size = 4096
    try:
        with open(file_path, "rb") as f:
            while chunk := f.read(chunk_size):
                md5.update(chunk)
        return md5.hexdigest()
    except Exception as e:
        logger.error(f"[get_file_md5] 计算出错：{str(e)}")
        raise e

def check_file_md5(md5: str):
    if not os.path.exists(get_abs_path(chroma_conf["md5_path"])):
        open(get_abs_path(chroma_conf["md5_path"]), 'w', encoding='utf-8').close()
        return False
    for line in open(get_abs_path(chroma_conf["md5_path"]), 'r', encoding='utf-8').readlines():
        if md5 == line.strip():
            return True
    return False

def save_file_md5(md5: str):
    with open(get_abs_path(chroma_conf["md5_path"]), 'a', encoding='utf-8') as f:
        f.write(md5 + '\n')

def get_allowed_file_paths(dir_path: str, allowed_types: tuple[str]) -> tuple:
    if not os.path.isdir(dir_path):
        logger.error(f"[get_allowed_files] 不是目录：{dir_path}")
        return ()
    file_paths = []
    for fn in os.listdir(dir_path):
        if fn.endswith(allowed_types):
            file_paths.append(os.path.join(dir_path, fn))
    return tuple(file_paths)

def get_file_documents(file_path: str) -> list[Document]:
    if file_path.endswith(".txt"):
        return text_loader(file_path)
    if file_path.endswith(".pdf"):
        return pdf_loader(file_path)
    return []

def pdf_loader(file_path: str, password: str = None) -> list[Document]:
    return PyPDFLoader(file_path, password).load()

def text_loader(file_path: str) -> list[Document]:
    return TextLoader(file_path, encoding="utf-8").load()
