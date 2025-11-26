import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory

st.set_page_config(page_title="LangChain Chatbot")

st.title("🤖 LangChain Chatbot")

llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0.6)

memory = ConversationBufferMemory()

chatbot = ConversationChain(
    llm=llm,
    memory=memory
)

user_input = st.text_input("Ask something:")

if st.button("Send"):
    if user_input:
        output = chatbot.run(user_input)
        st.write("### Response:")
        st.write(output)
