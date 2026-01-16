import streamlit as st
import os
from dotenv import load_dotenv
from ingestion import load_documents
from vectordb import get_vector_db
from rag_pipeline import answer_question

load_dotenv()

st.set_page_config(page_title="Gemini RAG", layout="wide")
st.title("📚 Gemini 2.5 Flash – Advanced RAG System")

# ---- Session State ----
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ---- Sidebar ----
st.sidebar.subheader("System Status")
st.sidebar.write("API Key Loaded:", bool(os.getenv("GOOGLE_API_KEY")))
st.sidebar.write("Vector DB Exists:", os.path.exists("vector_store"))

st.sidebar.divider()

uploaded_files = st.sidebar.file_uploader(
    "Upload Documents",
    accept_multiple_files=True
)

urls = st.sidebar.text_area("Enter URLs").splitlines()

if st.sidebar.button("📥 Ingest Documents"):
    if not uploaded_files and not urls:
        st.sidebar.warning("Please upload at least one file or URL.")
    else:
        with st.spinner("Indexing documents..."):
            docs = load_documents(uploaded_files, urls)

            if not docs:
                st.sidebar.warning(
                    "No valid text found in the uploaded files or URLs."
                )
            else:
                db = get_vector_db()
                db.add_documents(docs)
                db.persist()
                st.sidebar.success(
                    f"{len(docs)} chunks indexed successfully!"
                )

# ---- Display Chat History ----
for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ---- Chat Input ----
query = st.chat_input("Ask your question")

if query:
    st.session_state.chat_history.append(
        {"role": "user", "content": query}
    )

    with st.chat_message("user"):
        st.write(query)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            answer, sources, confidence = answer_question(query)

            st.write(answer)

            st.markdown(
                f"**Confidence Score:** `{confidence}` "
                + ("🟢 High" if confidence >= 0.7 else "🟡 Medium" if confidence >= 0.4 else "🔴 Low")
            )

            if sources:
                st.markdown("**Sources:**")
                for s in sources:
                    st.markdown(f"- {s}")

    st.session_state.chat_history.append(
        {"role": "assistant", "content": answer}
    )
