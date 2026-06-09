from knowledge_service import KnowledgeService
import time
import streamlit as st

st.title("知识库更新服务")
file = st.file_uploader(
    label="文件上传",
    help="上传TXT文件以载入知识库",
    type=['txt'],
    accept_multiple_files=False
)
st.divider()

if "knowledge_service" not in st.session_state:
    st.session_state['knowledge_service'] = KnowledgeService()

if file is not None:
    text = file.getvalue().decode("utf-8")
    file_name = file.name
    file_type = file.type
    file_size = file.size / 1024

    st.subheader(f"文件：{file_name}")
    st.write(f"格式：{file_type} | 大小：{file_size:.2f} KB ")

    with st.spinner("正在添加至知识库..."):
        time.sleep(1)
        if st.session_state['knowledge_service'].add_knowledge(file_name, text):
            st.write("[知识库服务] 知识已添加")
        else:
            st.write("[知识库服务] 知识已存在")
