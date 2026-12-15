
import streamlit as st
from rag_pipeline import (
    extract_text,
    create_chunks,
    create_vector_store,
    answer_question
)

st.set_page_config(
    page_title="AI PDF Chatbot",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Generative AI Document Assistant")
st.caption("Powered by LangChain, Gemini, FAISS and RAG")

with st.sidebar:
    st.header("Upload Documents")

    pdf_files = st.file_uploader(
        "Upload PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Process Documents"):
        if not pdf_files:
            st.warning("Please upload a PDF.")
        else:
            try:
                with st.spinner("Processing documents..."):
                    text = extract_text(pdf_files)

                    if not text.strip():
                        st.error("No readable text found.")
                    else:
                        chunks = create_chunks(text)

                        st.session_state.vector_store = (
                            create_vector_store(chunks)
                        )

                        st.success("Documents processed!")
                        st.info(f"Total chunks: {len(chunks)}")

            except Exception as e:
                st.error(str(e))

question = st.text_input(
    "Ask a question about your documents"
)

if st.button("Generate Answer"):
    if not question.strip():
        st.warning("Please enter a question.")

    elif "vector_store" not in st.session_state:
        st.warning("Please process your documents first.")

    else:
        try:
            with st.spinner("Generating answer..."):
                answer = answer_question(
                    question,
                    st.session_state.vector_store
                )

                st.subheader("AI Answer")
                st.write(answer)

        except Exception as e:
            st.error(str(e))
