import streamlit as st
from backend import workflow
from langchain_core.messages import HumanMessage

CONFIG = {"configurable" : {"thread_id" : "1"}}

if "message_history" not in st.session_state:
    st.session_state["message_history"] = []
    
st.sidebar.title("My Chatbot")
st.sidebar.button("New Chat")

for message in st.session_state["message_history"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

prompt = st.chat_input("Ask something")

if prompt:

    with st.chat_message("user"):
        st.write(prompt)
        st.session_state["message_history"].append({"role" : "user", "content" : prompt})

    with st.chat_message("assistant"):        
        ai_message = st.write_stream(message_chunk.content for message_chunk, metadata in workflow.stream( 
            {"message" : HumanMessage(content=prompt)}, config = CONFIG,
            stream_mode="messages",
        ))
        st.session_state["message_history"].append({"role" : "assistant", "content" : ai_message})
        