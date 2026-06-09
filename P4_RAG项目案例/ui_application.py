from rag_service import RagService

import configuration as conf
import streamlit as st


st.title("智能客服")
st.divider()

if "rag" not in st.session_state:
    st.session_state["rag"] = RagService()
if "history" not in st.session_state:
    st.session_state["history"] = []

for message in st.session_state["history"]:
    st.chat_message(message["role"]).write(message["content"])

prompt = st.chat_input()

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["history"].append({"role": "user", "content": prompt})

    with st.spinner("AI思考中..."):
        ai_message_stream = st.session_state["rag"].chain.stream({"input": prompt}, conf.session_conf)
        ai_message = st.chat_message("assistant").write_stream(ai_message_stream)
        st.session_state["history"].append({"role": "assistant", "content": ai_message})
