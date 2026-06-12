import streamlit as st

from rag.rag_engine import ask


st.set_page_config(
    page_title="Laravel Assistant",
    page_icon="🤖"
)


st.title(
    "🤖 Laravel Documentation Assistant"
)


# ------------------
# Memory
# ------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):
        st.write(
            message["content"]
        )


question = st.chat_input(
    "Ask Laravel..."
)


if question:


    st.session_state.messages.append(
        {
            "role":"user",
            "content":question
        }
    )


    with st.chat_message(
        "user"
    ):
        st.write(question)


    answer = ask(
        question,
        st.session_state.messages
    )


    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
    )


    with st.chat_message(
        "assistant"
    ):
        st.write(answer)