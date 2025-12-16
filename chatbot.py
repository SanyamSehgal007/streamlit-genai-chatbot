# IMP -> st.chat_message(),st.markdown(),st.chat_input()

from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

load_dotenv() # loading the env variables

#setting up page config
st.set_page_config(
    page_icon="🤖",
    page_title="ChatBot",
    layout="centered"
)

st.title("💬 Generative AI Chatbot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]

# load the chat_history

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

llm=ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.0
)

user_input=st.chat_input("Ask Sanyam's ChatBot...")

if user_input:
    st.chat_message("user").markdown(user_input) #show user input
    st.session_state.chat_history.append({"role":"user","content":user_input})

response=llm.invoke(
    input=[{"role":"system","content":"You are a helpful assistant"},*st.session_state.chat_history]
)

assistant_response=response.content

st.session_state.chat_history.append({"role":"assistant","content":assistant_response})

with st.chat_message("assistant"):
    st.markdown(assistant_response)






