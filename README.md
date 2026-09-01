# 🤖 NVIDIA NIM - PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with **Python, LangChain, NVIDIA NIM, Meta Llama 3.1 70B Instruct, NVIDIA Nemotron embeddings, FAISS, and Streamlit**.

The application allows users to ask questions about PDF documents stored in the `us_census` folder. Instead of relying on the LLM's general knowledge, the app retrieves relevant information from the uploaded PDFs and provides that context to the LLM before generating an answer — reducing hallucination and grounding responses in real source data.

---

## 📌 1. Project Overview

This project demonstrates an end-to-end **PDF Question Answering system using RAG**.

The application currently processes two U.S. Census PDF documents:
- `p20-587.pdf`
- `p25-1144.pdf`

The application successfully loads:
- **42 PDF pages**
- **215 text chunks**

The chunks are converted into vector embeddings using **NVIDIA Nemotron 3 Embed 1B** and stored in a **FAISS** vector database.

**When a user asks a question:**
1. The question is received by Streamlit.
2. FAISS searches for the most relevant document chunks.
3. The retrieved chunks are added to the prompt.
4. Meta Llama 3.1 70B Instruct generates the answer.
5. The application displays the answer and retrieved source documents.

---

## 🏗️ 2. Architecture Diagram

```
            ┌──────────────────────┐
            │    User / Browser    │
            └──────────┬───────────┘
                        │ Question
                        ▼
            ┌──────────────────────┐
            │      Streamlit       │
            │     Web Interface    │
            └──────────┬───────────┘
                        ▼
            ┌──────────────────────┐
            │   Question Query     │
            └──────────┬───────────┘
                        ▼
            ┌──────────────────────┐
            │    FAISS Retriever   │
            │  Similarity Search   │
            └──────────┬───────────┘
                        │ Top Relevant Chunks
                        ▼
┌────────────────────────────────────────────┐
│              PDF Knowledge Base             │
│                                              │
│  PDF Documents                              │
│       ↓                                     │
│  PyPDFDirectoryLoader                       │
│       ↓                                     │
│  Text Splitting                             │
│       ↓                                     │
│  215 Text Chunks                            │
│       ↓                                     │
│  NVIDIA Nemotron 3 Embed 1B                 │
│       ↓                                     │
│  FAISS Vector Database                      │
└────────────────────┬─────────────────────────┘
                      ▼
            ┌──────────────────────┐
            │ Retrieved Context    │
            │ + User Question      │
            └──────────┬───────────┘
                        ▼
            ┌──────────────────────┐
            │ NVIDIA NIM Endpoint  │
            │  Llama 3.1 70B       │
            │  Instruct            │
            └──────────┬───────────┘
                        ▼
            ┌──────────────────────┐
            │    Final Answer      │
            └──────────────────────┘
```

---

## 🔄 3. RAG Workflow

### Stage 1 — Document Ingestion
```
PDF Documents → PyPDFDirectoryLoader → Document Pages
→ RecursiveCharacterTextSplitter → Text Chunks
→ NVIDIA Nemotron Embeddings → Vector Representations → FAISS
```

**Current dataset:**
| Metric | Value |
|---|---|
| PDF Files | 2 |
| PDF Pages | 42 |
| Text Chunks | 215 |
| Vector Database | FAISS |

### Stage 2 — Question Answering
```
User Question → Convert to Embedding → FAISS Similarity Search
→ Retrieve Relevant Chunks → Build Context
→ Send Context + Question to Llama 3.1 70B
→ Generate Answer → Display Answer + Sources
```

---

## 🛠️ 4. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| Streamlit | Web interface |
| LangChain | RAG application framework |
| NVIDIA NIM | LLM / embedding inference endpoints |
| Meta Llama 3.1 70B Instruct | Answer generation |
| NVIDIA Nemotron 3 Embed 1B | Text embeddings |
| FAISS | Vector similarity search |
| PyPDFDirectoryLoader | PDF document loading |
| RecursiveCharacterTextSplitter | Document chunking |
| python-dotenv | Environment variable management |

---

## 🚀 5. NVIDIA NIM

NVIDIA NIM provides inference microservices for deploying and accessing optimized AI models. In this project, NVIDIA's **hosted inference endpoints** are accessed through the LangChain NVIDIA integration for both LLM inference and text embeddings — allowing the app to use NVIDIA-optimized models without running a large 70B model locally.

> **Note:** This project uses NVIDIA's hosted API endpoints and does not require running a local NIM container with a dedicated GPU. A production deployment could alternatively use downloadable NIM containers on appropriate NVIDIA GPU infrastructure.

---

## 🧠 6. Meta Llama 3.1 70B Instruct

Model used: `meta/llama-3.1-70b-instruct`

Responsible for generating the final answer from the user's question plus retrieved document context. Used for natural language understanding, question answering, and context-based generation. Retrieval itself is handled by FAISS, not the LLM.

---

## 🔢 7. NVIDIA Nemotron Embedding Model

Model used: `nvidia/nemotron-3-embed-1b`

Converts text into numerical vector representations (e.g. `"Population growth in the United States"` → `[0.12, -0.45, 0.78, ...]`). The same embedding process is applied to both document chunks and user queries, enabling FAISS to compare vectors and find semantically similar content — even when exact wording differs from a keyword search.

---

## 🗄️ 8. FAISS Vector Database

FAISS (Facebook AI Similarity Search) stores the embeddings of all 215 document chunks. On each query, the question is embedded and compared against stored vectors to retrieve the most relevant chunks, which are then passed to the LLM as context.

**Why FAISS:** fast, lightweight, easy to run locally, well suited for similarity search, and integrates cleanly with LangChain.

---

## 📁 9. Project Folder Structure

```
NVIDIA-NIM-PDF-RAG-Chatbot/
│
├── finalapp.py          # Main Streamlit app containing the RAG pipeline
├── app.py                # Supporting/application code
├── requirements.txt      # Python dependencies
├── .gitignore
├── README.md
└── us_census/
    ├── p20-587.pdf
    └── p25-1144.pdf
```

`.env` (not committed) contains the NVIDIA API key and is excluded via `.gitignore`.

---

## ⚙️ 10. Installation Instructions

```bash
# Clone the repository
git clone https://github.com/Anipireddy-Pavan/NVIDIA-NIM-PDF-RAG-Chatbot.git
cd NVIDIA-NIM-PDF-RAG-Chatbot

# Create virtual environment (Windows)
python -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🔐 11. .env Configuration

Create a `.env` file in the project root:

```
NVIDIA_API_KEY=your_nvidia_api_key
```

**Never commit your API key to GitHub.** The `.gitignore` includes:

```
.env
.venv/
__pycache__/
*.pyc
.streamlit/
.vscode/
.idea/
*.faiss
*.pkl
```

The app loads the key via:

```python
from dotenv import load_dotenv
load_dotenv()
```

---

## ▶️ 12. How to Run

```bash
python -m streamlit run finalapp.py
```

Streamlit will open a local URL (typically `http://localhost:8501`). Then:

1. Open the application.
2. Click **Create / Load Vector Database**.
3. Wait for the PDF documents to be processed.
4. Confirm the vector database is ready.
5. Enter a question.
6. View the generated answer and retrieved source documents.

---

## ❓ 13. Example Questions

- What is the projected population of the United States?
- What factors affect future population projections?
- How does fertility affect population projections?
- What assumptions were made about international migration?
- How is the working-age population expected to change?

---

## 🖼️ 14. Screenshots

*(Add screenshots to a `screenshots/` folder and reference them here)*

```
screenshots/
├── chatbot-home.png
├── vector-database.png
└── rag-answer.png
```

Recommended: screenshots showing the vector database ready state (42 pages / 215 chunks), a sample answer, and the retrieved source documents — this demonstrates the full pipeline working end-to-end.

---

## 🎤 15. Interview Explanation

> *"I built a PDF-based RAG chatbot using LangChain, NVIDIA NIM, FAISS, and Streamlit. The application loads PDF documents from a local directory using PyPDFDirectoryLoader and splits them into chunks using RecursiveCharacterTextSplitter — in my dataset, two PDFs resulted in 42 pages and 215 text chunks.*
>
> *I generated embeddings for those chunks using NVIDIA's Nemotron embedding model and stored the vectors in FAISS. When a user asks a question, I convert the query into an embedding and run a similarity search against FAISS to retrieve the most relevant chunks.*
>
> *Those chunks are passed as context, along with the user's question, to Meta Llama 3.1 70B Instruct via NVIDIA's inference endpoint. The model generates the final answer grounded in that retrieved context. The Streamlit interface then displays both the answer and its source documents."*

**Architecture in one sentence:** *FAISS handles retrieval, NVIDIA Nemotron handles embeddings, and Llama 3.1 70B handles generation.*

---

## 🔮 16. Future Improvements

- Support multiple document formats (DOCX, TXT, HTML)
- Add conversational memory for multi-turn follow-up questions
- Deploy as a hosted web app (Streamlit Cloud / AWS)
- Add evaluation metrics (retrieval precision, answer relevance)
- Swap FAISS for a managed vector DB (Pinecone) for scalability

---

## ⚠️ 17. License & Disclaimer

This project is for educational and portfolio purposes. The included U.S. Census PDF documents are public government data. No proprietary or confidential data is used. Feel free to fork and adapt for your own learning.

---

## ⭐ Key Project Highlights

✅ End-to-end PDF RAG application
✅ NVIDIA NIM integration
✅ Meta Llama 3.1 70B Instruct
✅ NVIDIA Nemotron 3 Embed 1B
✅ FAISS vector database
✅ LangChain orchestration
✅ Streamlit UI
✅ 42 PDF pages processed / 215 text chunks created
✅ Semantic document retrieval with source display
✅ Environment-variable based API key management

---

## 👨‍💻 Author

**Pavan Anipireddy**
GitHub: [Anipireddy-Pavan](https://github.com/Anipireddy-Pavan)
