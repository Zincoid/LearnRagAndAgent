import time
import streamlit as st

from P6_Agent项目案例.agent.my_agent import MyAgent


def capture(generator, cache_list):  # 捕获
    for chunk in generator:
        cache_list.append(chunk)
        for char in chunk:
            time.sleep(0.01)
            yield char


st.title("智扫通机器人智能客服")
st.divider()

if "agent" not in st.session_state:
    st.session_state["agent"] = MyAgent()
if "history" not in st.session_state:
    st.session_state["history"] = []

for message in st.session_state["history"]:
    st.chat_message(message["role"]).write(message["content"])

prompt = st.chat_input()

if prompt:
    st.chat_message("user").write(prompt)
    st.session_state["history"].append({"role": "user", "content": prompt})

    ai_messages = []
    with st.spinner("AI思考中..."):
        ai_message_stream = st.session_state["agent"].stream(prompt)
        st.chat_message("assistant").write_stream(capture(ai_message_stream, ai_messages))
        st.session_state["history"].append({"role": "assistant", "content": ai_messages[-1]})
        st.rerun()
