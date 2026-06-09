import os

# User
operator = "Zincoid"
session_conf = {
    "configurable": {
        "session_id": "Zincoid"
    }
}

# Md5
md5_path = "./data/md5.txt"

# Chroma
collection_name = "rag_project_collection"
embedding_api_key = os.getenv('DASHSCOPE_API_KEY')
embedding_model = "text-embedding-v4"
persist_directory = "/mnt/y/Data/Chroma"

# Spliter
chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
split_lower_bound = 1000

# Vector Search
k = 1

# Chat
chat_model = "qwen3-max"
chat_api_key = os.getenv('DASHSCOPE_API_KEY')
history_path = "./data/history"
