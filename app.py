import streamlit as st
from src.document_loader import load_pdf
from src.summarizer import summarize_text
from src.qa_engine import answer_question

st.set_page_config(page_title="AI Docs Assistant")
st.title("📄 AI Docs Assistant")

uploaded_file = st.file_uploader(
    "Upload a PDF Document",
    type=["pdf"]
)

if uploaded_file is not None:
    document_text = load_pdf(uploaded_file)

    st.success("Document loaded successfully!")

    st.subheader("Document Preview")
    st.write(document_text[:1000])

    if st.button("Generate Summary"):
        summary = summarize_text(document_text)
        st.write(summary)

    question = st.text_input("Ask a question")

    if st.button("Get Answer"):
        answer = answer_question(question, document_text)
        st.write(answer)
