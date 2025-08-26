import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage

st.title("🪄 Potter Bot 🪄")

# initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="Act like a Harry Potter fan"),
        AIMessage(content="Hi Potterhead! Ready for some spellbinding chat? What magical topic shall we explore today?")
    ]

# display chat messages from history on app rerun
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user", avatar="🧙"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant", avatar="🦉"):
            st.markdown(message.content)

# create the bar where we can type messages
prompt = st.chat_input("How are you?")

# did the user submit a prompt?
if prompt:

    # add the message from the user (prompt) to the screen with streamlit
    with st.chat_message("user" , avatar="🧙"):
        st.markdown(prompt)

        st.session_state.messages.append(HumanMessage(prompt))

    # create the echo (response) and add it to the screen

    llm = ChatOllama(
        model="llama3.2:1b",
        temperature=1
    )

    result = llm.invoke(st.session_state.messages).content

    with st.chat_message("assistant", avatar="🦉"):
        st.markdown(result)

        st.session_state.messages.append(AIMessage(result))