import os
from pathlib import Path

import streamlit as st

from dotenv import load_dotenv

from langchain_nvidia_ai_endpoints import NVIDIAEmbeddings, ChatNVIDIA

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS

from langchain_core.prompts import ChatPromptTemplate


# ============================================================
# 1. Load Environment Variables
# ============================================================

load_dotenv()

NVIDIA_API_KEY = os.getenv("NVIDIA_API_KEY")

if not NVIDIA_API_KEY:
    st.error("NVIDIA_API_KEY is not found in your .env file.")
    st.stop()


# ============================================================
# 2. Page Configuration
# ============================================================

st.set_page_config(
    page_title="NVIDIA NIM RAG Chatbot",
    page_icon="🤖",
    layout="wide"
)


# ============================================================
# 3. NVIDIA LLM
# ============================================================

llm = ChatNVIDIA(
    model="meta/llama-3.1-8b-instruct",
    temperature=0.2,
    max_completion_tokens=512
)


# ============================================================
# 4. Application Title
# ============================================================

st.title("🤖 NVIDIA NIM - PDF RAG Chatbot")

st.markdown(
    """
    Ask questions about the PDF documents stored in the
    **`us_census`** folder.

    **LLM:** Meta Llama 3.1 70B Instruct  
    **Embeddings:** NVIDIA Embeddings  
    **Vector Database:** FAISS
    """
)


# ============================================================
# 5. Create Vector Embeddings
# ============================================================

def vector_embedding():

    # Prevent rebuilding the vector database
    # every time Streamlit reruns
    if "vectors" in st.session_state:
        st.info("Vector database is already loaded.")
        return

    # --------------------------------------------------------
    # Get project directory
    # --------------------------------------------------------

    BASE_DIR = Path(__file__).resolve().parent

    # --------------------------------------------------------
    # PDF directory
    # --------------------------------------------------------

    PDF_DIR = BASE_DIR / "us_census"

    st.write(f"📂 PDF folder: `{PDF_DIR}`")

    # --------------------------------------------------------
    # Check folder
    # --------------------------------------------------------

    if not PDF_DIR.exists():

        st.error("PDF folder does not exist:")

        st.code(str(PDF_DIR))

        return

    # --------------------------------------------------------
    # Find PDF files
    # --------------------------------------------------------

    pdf_files = list(PDF_DIR.glob("*.pdf"))

    if not pdf_files:

        st.error(
            f"No PDF files found in:\n\n{PDF_DIR}"
        )

        return

    # --------------------------------------------------------
    # Display found PDFs
    # --------------------------------------------------------

    st.success(
        f"📄 Found {len(pdf_files)} PDF file(s)"
    )

    for pdf in pdf_files:
        st.write(f"• {pdf.name}")

    # --------------------------------------------------------
    # Load PDFs
    # --------------------------------------------------------

    with st.spinner("Loading PDF documents..."):

        loader = PyPDFDirectoryLoader(
            str(PDF_DIR)
        )

        documents = loader.load()

    # --------------------------------------------------------
    # Check extracted documents
    # --------------------------------------------------------

    if not documents:

        st.error(
            "PDF files were found, but no text could be extracted."
        )

        return

    st.success(
        f"✅ Loaded {len(documents)} document pages."
    )

    # ========================================================
    # 6. Text Splitting
    # ========================================================

    with st.spinner("Splitting documents into chunks..."):

        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        final_documents = text_splitter.split_documents(
            documents
        )

    st.success(
        f"✅ Created {len(final_documents)} text chunks."
    )

    # ========================================================
    # 7. NVIDIA Embeddings
    # ========================================================

    with st.spinner("Creating NVIDIA embeddings..."):

        embeddings = NVIDIAEmbeddings(
            model="nvidia/nemotron-3-embed-1b"
        )

    st.session_state.embeddings = embeddings

    # ========================================================
    # 8. FAISS Vector Database
    # ========================================================

    with st.spinner("Creating FAISS vector database..."):

        vectors = FAISS.from_documents(
            final_documents,
            embeddings
        )

    st.session_state.vectors = vectors

    # Store statistics
    st.session_state.document_count = len(documents)

    st.session_state.chunk_count = len(
        final_documents
    )

    st.success(
        "🎉 Vector database created successfully!"
    )


# ============================================================
# 9. Create Vector Database Button
# ============================================================

if st.button(
    "📚 Create / Load Vector Database",
    type="primary"
):

    vector_embedding()


# ============================================================
# 10. Vector Database Status
# ============================================================

if "vectors" in st.session_state:

    st.success("✅ Vector database is ready.")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "PDF Pages",
            st.session_state.get(
                "document_count",
                "N/A"
            )
        )

    with col2:

        st.metric(
            "Text Chunks",
            st.session_state.get(
                "chunk_count",
                "N/A"
            )
        )


# ============================================================
# 11. User Question
# ============================================================

question = st.text_input(
    "🔎 Ask a question about your documents:",
    placeholder="Example: What does the document say about population?"
)


# ============================================================
# 12. RAG Pipeline
# ============================================================

if question:

    if "vectors" not in st.session_state:

        st.warning(
            "⚠️ Please click "
            "'Create / Load Vector Database' first."
        )

    else:

        with st.spinner(
            "Searching documents and generating answer..."
        ):

            # ------------------------------------------------
            # Retrieve relevant documents
            # ------------------------------------------------

            retriever = (
                st.session_state.vectors
                .as_retriever(
                    search_kwargs={"k": 4}
                )
            )

            retrieved_docs = retriever.invoke(
                question
            )

            # ------------------------------------------------
            # Build context
            # ------------------------------------------------

            context = "\n\n".join(
                [
                    doc.page_content
                    for doc in retrieved_docs
                ]
            )

            # ------------------------------------------------
            # Prompt
            # ------------------------------------------------

            prompt = ChatPromptTemplate.from_messages(
                [
                    (
                        "system",
                        """
You are a helpful AI assistant answering
questions using the provided document context.

Rules:

1. Answer only using the provided context.
2. If the answer is not available in the context,
   say:
   "I don't know based on the provided documents."
3. Do not invent facts.
4. Give a clear and concise answer.
5. Use the document information directly.

Context:

{context}
"""
                    ),
                    (
                        "human",
                        "{question}"
                    )
                ]
            )

            # ------------------------------------------------
            # Create messages
            # ------------------------------------------------

            messages = prompt.format_messages(
                context=context,
                question=question
            )

            # ------------------------------------------------
            # Call NVIDIA Llama
            # ------------------------------------------------

            response = llm.invoke(
                messages
            )

            answer = response.content

        # ====================================================
        # 13. Display Answer
        # ====================================================

        st.subheader("🤖 Answer")

        st.write(answer)

        # ====================================================
        # 14. Display Sources
        # ====================================================

        st.subheader("📄 Retrieved Documents")

        for i, doc in enumerate(
            retrieved_docs
        ):

            with st.expander(
                f"Source {i + 1}"
            ):

                st.write(
                    doc.page_content
                )

                if doc.metadata:

                    st.caption(
                        f"Metadata: {doc.metadata}"
                    )