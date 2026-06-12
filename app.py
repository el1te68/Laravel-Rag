import streamlit as st

from rag.rag_engine import ask


st.set_page_config(
    page_title="Laravel Assistant",
    page_icon="🤖"
)

st.title(
    "🤖 Laravel Documentation Assistant"
)

st.write(
    "Ask questions about Laravel documentation."
)


question = st.text_input(
    "Your Question"
)


if st.button(
    "Ask"
):

    if question:

        with st.spinner(
            "Thinking..."
        ):

            answer = ask(
                question
            )

        st.markdown(
            "### Answer"
        )

        st.write(
            answer
        )