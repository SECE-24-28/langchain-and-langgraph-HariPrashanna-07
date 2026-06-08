import streamlit as st

from rag import create_vectorstore
from graph import graph

st.title("AI Marksheet Evaluator")

uploaded = st.file_uploader(
    "Upload Marksheet",
    type="pdf"
)

if uploaded:

    with open(
        uploaded.name,
        "wb"
    ) as f:
        f.write(uploaded.getbuffer())

    create_vectorstore(uploaded.name)

    st.success("Marksheet Uploaded")

    marks = st.text_area(
        "Paste Marks Summary"
    )

    if st.button("Analyze"):

        result = graph.invoke(
            {
                "marks": marks,
                "analysis": ""
            }
        )

        st.write(
            result["analysis"]
        )
