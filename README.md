🤖 NVIDIA NIM - PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with Python, LangChain, NVIDIA NIM, Meta Llama 3.1 70B Instruct, NVIDIA Nemotron embeddings, FAISS, and Streamlit.

The application allows users to ask questions about PDF documents stored in the us_census folder. Instead of asking the LLM to answer from its general knowledge, the application retrieves relevant information from the uploaded PDFs and provides that context to the LLM before generating the answer.


📌 1. Project Overview

This project demonstrates an end-to-end PDF Question Answering system using RAG.

The application currently processes two U.S. Census PDF documents:

p20-587.pdf
p25-1144.pdf

The application successfully loads:

42 PDF pages
215 text chunks

The chunks are converted into vector embeddings using NVIDIA Nemotron 3 Embed 1B and stored in a FAISS vector database.

When a user asks a question:

The question is received by Streamlit.
FAISS searches for the most relevant document chunks.
The retrieved chunks are added to the prompt.
Meta Llama 3.1 70B Instruct generates the answer.
The application displays the answer and retrieved source documents.

🏗️ 2. Architecture Diagram
                 
                    ┌──────────────────────┐
                    │    User / Browser    │
                    └──────────┬───────────┘
                               │
                               │ Question
                               ▼
                    ┌──────────────────────┐
                    │      Streamlit       │
                    │     Web Interface    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Question Query     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    FAISS Retriever   │
                    │  Similarity Search   │
                    └──────────┬───────────┘
                               │
                               │ Top Relevant
                               │ Chunks
                               ▼
        ┌────────────────────────────────────────────┐
        │              PDF Knowledge Base            │
        │                                            │
        │  PDF Documents                             │
        │       ↓                                    │
        │  PyPDFDirectoryLoader                      │
        │       ↓                                    │
        │  Text Splitting                            │
        │       ↓                                    │
        │  215 Text Chunks                           │
        │       ↓                                    │
        │  NVIDIA Nemotron 3 Embed 1B                │
        │       ↓                                    │
        │  FAISS Vector Database                     │
        └────────────────────┬───────────────────────┘
                             │
                             ▼
                    ┌──────────────────────┐
                    │ Retrieved Context    │
                    │ + User Question      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ NVIDIA NIM Endpoint  │
                    │                      │
                    │ Llama 3.1 70B        │
                    │ Instruct             │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Final Answer      │
                    └──────────────────────┘


🔄 3. RAG Workflow

The complete RAG pipeline consists of two major stages.

Stage 1 — Document Ingestion
PDF Documents
     ↓
PyPDFDirectoryLoader
     ↓
Document Pages
     ↓
RecursiveCharacterTextSplitter
     ↓
Text Chunks
     ↓
NVIDIA Nemotron Embeddings
     ↓
Vector Representations
     ↓
FAISS

The current document Contains:
PDF Files       : 2
PDF Pages       : 42
Text Chunks     : 215
Vector Database : FAISS

Stage 2: Question Answering.
User Question
     ↓
Convert Question to Embedding
     ↓
FAISS Similarity Search
     ↓
Retrieve Relevant Chunks
     ↓
Build Context
     ↓
Send Context + Question to Llama 3.1 70B
     ↓
Generate Answer
     ↓
Display Answer + Sources

🤖 NVIDIA NIM - PDF RAG Chatbot

Ask questions about the PDF documents stored in the us_cencus folder.

LLM: Meta Llama 3.1 70B Instruct
Embeddings: NVIDIA Embeddings
Vector Database: FAISS

No PDF documents were found in ./us_cencus

🔎 Ask a question about your documents:

Pasted code(2).py
Python
Pasted code(3).py
Python
Pasted code(4).py
Python

🎉 Successfully pushed to GitHub!

Your output confirms everything worked:

To https://github.com/Anipireddy-Pavan/NVIDIA-NIM-PDF-RAG-Chatbot.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.

Your repository is now here:

NVIDIA-NIM-PDF-RAG-Chatbot on GitHub

Current status
Git repository       ✅
main branch          ✅
Remote origin        ✅
Initial commit       ✅
GitHub push          ✅
.env protected       ✅
.venv protected      ✅
PDFs uploaded        ✅
RAG application      ✅
NVIDIA NIM           ✅
Llama 3.1 70B        ✅
FAISS                 ✅

And this:

nothing to commit, working tree clean

means your local project and GitHub are synchronized.

One thing I'd do next

Your repository currently doesn't appear to have a README.md. For a GenAI/AI Engineer interview portfolio, that's important.

I recommend adding a professional README containing:

Project overview
Architecture diagram
RAG workflow
Technologies used
NVIDIA NIM explanation
Llama 3.1 70B
Nemotron embedding model
FAISS
Project folder structure
Installation instructions
.env configuration
How to run Streamlit
Example questions
Screenshots
Interview explanation
Future improvements

Then:

git add README.md
git commit -m "Add project documentation"
git push

That would make the GitHub repository much more presentable to recruiters/interviewers.

Project overview
Architecture diagram
RAG workflow
Technologies used
NVIDIA NIM explanation
Llama 3.1 70B
Nemotron embedding model
FAISS
Project folder structure
Installation instructions
.env configuration
How to run Streamlit
Example questions
Screenshots
Interview explanation
Future improvements

Yes. I would make 17. License & Disclaimer the final section as well, because you're putting the project and Census PDFs on GitHub.

For your repository, use this structure:

Project Overview
Architecture Diagram
RAG Workflow
Technologies Used
NVIDIA NIM Explanation
Meta Llama 3.1 70B Instruct
NVIDIA Nemotron Embedding Model
FAISS Vector Database
Project Folder Structure
Installation Instructions
.env Configuration
How to Run Streamlit
Example Questions
Screenshots
Interview Explanation
Future Improvements
License & Disclaimer

I can create the complete README.md for your GitHub project based on the project you actually built, including the exact models and the 42-page/215-chunk results.

One correction I would make in the README: don't describe NVIDIA NIM as if you are running the NIM container locally. Your current project is using NVIDIA's hosted API endpoint through ChatNVIDIA/NVIDIAEmbeddings, while NIM also supports downloadable/self-hosted inference microservices. This distinction will make your README technically stronger.

Also, for screenshots, use the screenshot of your working Streamlit application showing:

Vector database is ready
PDF Pages: 42
Text Chunks: 215
Answer
Retrieved Documents

rather than screenshots of the terminal errors.

If you want, I can give you the 
ready-to-copy complete README.md now.

i want readme file.
🤖 NVIDIA NIM - PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with Python, LangChain, NVIDIA NIM, Meta Llama 3.1 70B Instruct, NVIDIA Nemotron embeddings, FAISS, and Streamlit.

The application allows users to ask questions about PDF documents stored in the us_census folder. Instead of asking the LLM to answer from its general knowledge, the application retrieves relevant information from the uploaded PDFs and provides that context to the LLM before generating the answer.

📌 1. Project Overview

This project demonstrates an end-to-end PDF Question Answering system using RAG.

The application currently processes two U.S. Census PDF documents:

p20-587.pdf
p25-1144.pdf

The application successfully loads:

42 PDF pages
215 text chunks

The chunks are converted into vector embeddings using NVIDIA Nemotron 3 Embed 1B and stored in a FAISS vector database.

When a user asks a question:

The question is received by Streamlit.
FAISS searches for the most relevant document chunks.
The retrieved chunks are added to the prompt.
Meta Llama 3.1 70B Instruct generates the answer.
The application displays the answer and retrieved source documents.
🏗️ 2. Architecture Diagram
                    
                    ┌──────────────────────┐
                    │    User / Browser    │
                    └──────────┬───────────┘
                               │
                               │ Question
                               ▼
                    ┌──────────────────────┐
                    │      Streamlit       │
                    │     Web Interface    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Question Query     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    FAISS Retriever   │
                    │  Similarity Search   │
                    └──────────┬───────────┘
                               │
                               │ Top Relevant
                               │ Chunks
                               ▼
        ┌────────────────────────────────────────────┐
        │              PDF Knowledge Base            │
        │                                            │
        │  PDF Documents                             │
        │       ↓                                    │
        │  PyPDFDirectoryLoader                      │
        │       ↓                                    │
        │  Text Splitting                            │
        │       ↓                                    │
        │  215 Text Chunks                           │
        │       ↓                                    │
        │  NVIDIA Nemotron 3 Embed 1B                │
        │       ↓                                    │
        │  FAISS Vector Database                     │
        └────────────────────┬───────────────────────┘
                             │
                             ▼
                    ┌──────────────────────┐
                    │ Retrieved Context    │
                    │ + User Question      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ NVIDIA NIM Endpoint  │
                    │                      │
                    │ Llama 3.1 70B        │
                    │ Instruct             │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Final Answer      │
                    └──────────────────────┘
🔄 3. RAG Workflow

The complete RAG pipeline consists of two major stages.

Stage 1 — Document Ingestion
PDF Documents
     ↓
PyPDFDirectoryLoader
     ↓
Document Pages
     ↓
RecursiveCharacterTextSplitter
     ↓
Text Chunks
     ↓
NVIDIA Nemotron Embeddings
     ↓
Vector Representations
     ↓
FAISS

The current dataset contains:

PDF Files       : 2
PDF Pages       : 42
Text Chunks     : 215
Vector Database : FAISS
Stage 2 — Question Answering
User Question
     ↓
Convert Question to Embedding
     ↓
FAISS Similarity Search
     ↓
Retrieve Relevant Chunks
     ↓
Build Context
     ↓
Send Context + Question to Llama 3.1 70B
     ↓
Generate Answer
     ↓
Display Answer + Sources


🛠️ 4. Technologies Used

| Technology                     | Purpose                           |
| ------------------------------ | --------------------------------- |
| Python                         | Application development           |
| Streamlit                      | Web interface                     |
| LangChain                      | RAG application framework         |
| NVIDIA NIM                     | LLM/embedding inference endpoints |
| Meta Llama 3.1 70B Instruct    | Answer generation                 |
| NVIDIA Nemotron 3 Embed 1B     | Text embeddings                   |
| FAISS                          | Vector similarity search          |
| PyPDFDirectoryLoader           | PDF document loading              |
| RecursiveCharacterTextSplitter | Document chunking                 |
| python-dotenv                  | Environment variable management   |



🚀 5. NVIDIA NIM

NVIDIA NIM provides inference microservices for deploying and accessing optimized AI models.

In this project, NVIDIA's hosted inference endpoints are accessed through the LangChain NVIDIA integration.

The application uses NVIDIA endpoints for:

LLM inference
Text embeddings

This allows the application to use NVIDIA-optimized models without requiring the project to locally run a large 70B model on the developer's machine.

Important distinction

This project uses NVIDIA's hosted API endpoints.

It does not require running a local NVIDIA NIM container with a dedicated GPU.

A production deployment could alternatively use downloadable NIM containers on appropriate NVIDIA GPU infrastructure.


🧠 6. Meta Llama 3.1 70B Instruct
The project uses: "meta/llama-3.1-70b-instruct" as the generation model.

It is responsible for generating the final answer based on:
User Question
      +
Retrieved Document Context
      ↓
Llama 3.1 70B
      ↓
Final Answer

The model is used for:
Natural language understanding
Question answering
Context-based generation
Text generation

The model is not directly responsible for searching the PDFs.

The retrieval is handled by FAISS.


🔢 7. NVIDIA Nemotron Embedding Model
The project uses: nvidia/nemotron-3-embed-1b for generate embeddings.
Embeddings convert text into numerical vector representations.

Example :
"Population growth in the United States"
                 ↓
        Embedding Model
                 ↓
       [0.12, -0.45, 0.78, ...]

The same embedding process is used for:
> Document chunks
> User queries

This allows FAISS to compare the query vector against document vectors and find semantically similar content.

Why embeddings are needed
A traditional keyword search might look for exact words.
Embedding-based retrieval can identify semantically related content even when the exact wording differs.


🗄️ 8. FAISS Vector Database

FAISS (Facebook AI Similarity Search) is used as the vector store.
The application stores the embeddings of the 215 document chunks in FAISS.

When the user asks a question:
Question
   ↓
Question Embedding
   ↓
FAISS Similarity Search
   ↓
Most Relevant Chunks

The application then provides the retrieved chunks to the LLM as context.


Why FAISS?

FAISS is useful for this project because it is:

Fast
Lightweight
Easy to use locally
Well suited for similarity search
Easy to integrate with LangChain

🤖 NVIDIA NIM - PDF RAG Chatbot

Ask questions about the PDF documents stored in the us_cencus folder.

LLM: Meta Llama 3.1 70B Instruct
Embeddings: NVIDIA Embeddings
Vector Database: FAISS

No PDF documents were found in ./us_cencus

🔎 Ask a question about your documents:

Pasted code(2).py
Python
Pasted code(3).py
Python
Pasted code(4).py
Python

🎉 Successfully pushed to GitHub!

Your output confirms everything worked:

To https://github.com/Anipireddy-Pavan/NVIDIA-NIM-PDF-RAG-Chatbot.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.

Your repository is now here:

NVIDIA-NIM-PDF-RAG-Chatbot on GitHub

Current status
Git repository       ✅
main branch          ✅
Remote origin        ✅
Initial commit       ✅
GitHub push          ✅
.env protected       ✅
.venv protected      ✅
PDFs uploaded        ✅
RAG application      ✅
NVIDIA NIM           ✅
Llama 3.1 70B        ✅
FAISS                 ✅

And this:

nothing to commit, working tree clean

means your local project and GitHub are synchronized.

One thing I'd do next

Your repository currently doesn't appear to have a README.md. For a GenAI/AI Engineer interview portfolio, that's important.

I recommend adding a professional README containing:

Project overview
Architecture diagram
RAG workflow
Technologies used
NVIDIA NIM explanation
Llama 3.1 70B
Nemotron embedding model
FAISS
Project folder structure
Installation instructions
.env configuration
How to run Streamlit
Example questions
Screenshots
Interview explanation
Future improvements

Then:

git add README.md
git commit -m "Add project documentation"
git push

That would make the GitHub repository much more presentable to recruiters/interviewers.

Project overview
Architecture diagram
RAG workflow
Technologies used
NVIDIA NIM explanation
Llama 3.1 70B
Nemotron embedding model
FAISS
Project folder structure
Installation instructions
.env configuration
How to run Streamlit
Example questions
Screenshots
Interview explanation
Future improvements

Yes. I would make 17. License & Disclaimer the final section as well, because you're putting the project and Census PDFs on GitHub.

For your repository, use this structure:

Project Overview
Architecture Diagram
RAG Workflow
Technologies Used
NVIDIA NIM Explanation
Meta Llama 3.1 70B Instruct
NVIDIA Nemotron Embedding Model
FAISS Vector Database
Project Folder Structure
Installation Instructions
.env Configuration
How to Run Streamlit
Example Questions
Screenshots
Interview Explanation
Future Improvements
License & Disclaimer

I can create the complete README.md for your GitHub project based on the project you actually built, including the exact models and the 42-page/215-chunk results.

One correction I would make in the README: don't describe NVIDIA NIM as if you are running the NIM container locally. Your current project is using NVIDIA's hosted API endpoint through ChatNVIDIA/NVIDIAEmbeddings, while NIM also supports downloadable/self-hosted inference microservices. This distinction will make your README technically stronger.

Also, for screenshots, use the screenshot of your working Streamlit application showing:

Vector database is ready
PDF Pages: 42
Text Chunks: 215
Answer
Retrieved Documents

rather than screenshots of the terminal errors.

If you want, I can give you the 
ready-to-copy complete README.md now.

i want readme file.
🤖 NVIDIA NIM - PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with Python, LangChain, NVIDIA NIM, Meta Llama 3.1 70B Instruct, NVIDIA Nemotron embeddings, FAISS, and Streamlit.

The application allows users to ask questions about PDF documents stored in the us_census folder. Instead of asking the LLM to answer from its general knowledge, the application retrieves relevant information from the uploaded PDFs and provides that context to the LLM before generating the answer.

📌 1. Project Overview

This project demonstrates an end-to-end PDF Question Answering system using RAG.

The application currently processes two U.S. Census PDF documents:

p20-587.pdf
p25-1144.pdf

The application successfully loads:

42 PDF pages
215 text chunks

The chunks are converted into vector embeddings using NVIDIA Nemotron 3 Embed 1B and stored in a FAISS vector database.

When a user asks a question:

The question is received by Streamlit.
FAISS searches for the most relevant document chunks.
The retrieved chunks are added to the prompt.
Meta Llama 3.1 70B Instruct generates the answer.
The application displays the answer and retrieved source documents.
🏗️ 2. Architecture Diagram
                  
                    ┌──────────────────────┐
                    │    User / Browser    │
                    └──────────┬───────────┘
                               │
                               │ Question
                               ▼
                    ┌──────────────────────┐
                    │      Streamlit       │
                    │     Web Interface    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Question Query     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    FAISS Retriever   │
                    │  Similarity Search   │
                    └──────────┬───────────┘
                               │
                               │ Top Relevant
                               │ Chunks
                               ▼
        ┌────────────────────────────────────────────┐
        │              PDF Knowledge Base            │
        │                                            │
        │  PDF Documents                             │
        │       ↓                                    │
        │  PyPDFDirectoryLoader                      │
        │       ↓                                    │
        │  Text Splitting                            │
        │       ↓                                    │
        │  215 Text Chunks                           │
        │       ↓                                    │
        │  NVIDIA Nemotron 3 Embed 1B                │
        │       ↓                                    │
        │  FAISS Vector Database                     │
        └────────────────────┬───────────────────────┘
                             │
                             ▼
                    ┌──────────────────────┐
                    │ Retrieved Context    │
                    │ + User Question      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ NVIDIA NIM Endpoint  │
                    │                      │
                    │ Llama 3.1 70B        │
                    │ Instruct             │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Final Answer      │
                    └──────────────────────┘
🔄 3. RAG Workflow

The complete RAG pipeline consists of two major stages.

Stage 1 — Document Ingestion
PDF Documents
     ↓
PyPDFDirectoryLoader
     ↓
Document Pages
     ↓
RecursiveCharacterTextSplitter
     ↓
Text Chunks
     ↓
NVIDIA Nemotron Embeddings
     ↓
Vector Representations
     ↓
FAISS

The current dataset contains:

PDF Files       : 2
PDF Pages       : 42
Text Chunks     : 215
Vector Database : FAISS
Stage 2 — Question Answering
User Question
     ↓
Convert Question to Embedding
     ↓
FAISS Similarity Search
     ↓
Retrieve Relevant Chunks
     ↓
Build Context
     ↓
Send Context + Question to Llama 3.1 70B
     ↓
Generate Answer
     ↓
Display Answer + Sources
🛠️ 4. Technologies Used
Technology	Purpose
Python	Application development
Streamlit	Web interface
LangChain	RAG application framework
NVIDIA NIM	LLM/embedding inference endpoints
Meta Llama 3.1 70B Instruct	Answer generation
NVIDIA Nemotron 3 Embed 1B	Text embeddings
FAISS	Vector similarity search
PyPDFDirectoryLoader	PDF document loading
RecursiveCharacterTextSplitter	Document chunking
python-dotenv	Environment variable management
🚀 5. NVIDIA NIM

NVIDIA NIM provides inference microservices for deploying and accessing optimized AI models.

In this project, NVIDIA's hosted inference endpoints are accessed through the LangChain NVIDIA integration.

The application uses NVIDIA endpoints for:

LLM inference
Text embeddings

This allows the application to use NVIDIA-optimized models without requiring the project to locally run a large 70B model on the developer's machine.

Important distinction

This project uses NVIDIA's hosted API endpoints.

It does not require running a local NVIDIA NIM container with a dedicated GPU.

A production deployment could alternatively use downloadable NIM containers on appropriate NVIDIA GPU infrastructure.

🧠 6. Meta Llama 3.1 70B Instruct

The project uses:

meta/llama-3.1-70b-instruct

as the generation model.

It is responsible for generating the final answer based on:

User Question
      +
Retrieved Document Context
      ↓
Llama 3.1 70B
      ↓
Final Answer

The model is used for:

Natural language understanding
Question answering
Context-based generation
Text generation

The model is not directly responsible for searching the PDFs.

The retrieval is handled by FAISS.

🔢 7. NVIDIA Nemotron Embedding Model

The project uses:

nvidia/nemotron-3-embed-1b

for generating embeddings.

Embeddings convert text into numerical vector representations.

For example:

"Population growth in the United States"
                 ↓
        Embedding Model
                 ↓
       [0.12, -0.45, 0.78, ...]

The same embedding process is used for:

Document chunks
User queries

This allows FAISS to compare the query vector against document vectors and find semantically similar content.

Why embeddings are needed

A traditional keyword search might look for exact words.

Embedding-based retrieval can identify semantically related content even when the exact wording differs.

🗄️ 8. FAISS Vector Database

FAISS (Facebook AI Similarity Search) is used as the vector store.

The application stores the embeddings of the 215 document chunks in FAISS.

When the user asks a question:

Question
   ↓
Question Embedding
   ↓
FAISS Similarity Search
   ↓
Most Relevant Chunks

The application then provides the retrieved chunks to the LLM as context.

Why FAISS?

FAISS is useful for this project because it is:

Fast
Lightweight
Easy to use locally
Well suited for similarity search
Easy to integrate with LangChain


📁 9. Project Folder Structure
NVIDIA-NIM-PDF-RAG-Chatbot/
│
├── finalapp.py
│
├── app.py
│
├── requirements.txt
│
├── .gitignore
│
├── README.md
│
└── us_census/
    │
    ├── p20-587.pdf
    │
    └── p25-1144.pdf


Files

finalapp.py

Main Streamlit application containing the RAG pipeline.

app.py

Supporting/application code.

requirements.txt

Python dependencies required by the project.

us_census/

Directory containing the PDF knowledge base.

.env

Contains the NVIDIA API key.

.env is intentionally excluded from GitHub using .gitignore.


🤖 NVIDIA NIM - PDF RAG Chatbot

Ask questions about the PDF documents stored in the us_cencus folder.

LLM: Meta Llama 3.1 70B Instruct
Embeddings: NVIDIA Embeddings
Vector Database: FAISS

No PDF documents were found in ./us_cencus

🔎 Ask a question about your documents:

Pasted code(2).py
Python
Pasted code(3).py
Python
Pasted code(4).py
Python

🎉 Successfully pushed to GitHub!

Your output confirms everything worked:

To https://github.com/Anipireddy-Pavan/NVIDIA-NIM-PDF-RAG-Chatbot.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.

Your repository is now here:

NVIDIA-NIM-PDF-RAG-Chatbot on GitHub

Current status
Git repository       ✅
main branch          ✅
Remote origin        ✅
Initial commit       ✅
GitHub push          ✅
.env protected       ✅
.venv protected      ✅
PDFs uploaded        ✅
RAG application      ✅
NVIDIA NIM           ✅
Llama 3.1 70B        ✅
FAISS                 ✅

And this:

nothing to commit, working tree clean

means your local project and GitHub are synchronized.

One thing I'd do next

Your repository currently doesn't appear to have a README.md. For a GenAI/AI Engineer interview portfolio, that's important.

I recommend adding a professional README containing:

Project overview
Architecture diagram
RAG workflow
Technologies used
NVIDIA NIM explanation
Llama 3.1 70B
Nemotron embedding model
FAISS
Project folder structure
Installation instructions
.env configuration
How to run Streamlit
Example questions
Screenshots
Interview explanation
Future improvements

Then:

git add README.md
git commit -m "Add project documentation"
git push

That would make the GitHub repository much more presentable to recruiters/interviewers.

Project overview
Architecture diagram
RAG workflow
Technologies used
NVIDIA NIM explanation
Llama 3.1 70B
Nemotron embedding model
FAISS
Project folder structure
Installation instructions
.env configuration
How to run Streamlit
Example questions
Screenshots
Interview explanation
Future improvements

Yes. I would make 17. License & Disclaimer the final section as well, because you're putting the project and Census PDFs on GitHub.

For your repository, use this structure:

Project Overview
Architecture Diagram
RAG Workflow
Technologies Used
NVIDIA NIM Explanation
Meta Llama 3.1 70B Instruct
NVIDIA Nemotron Embedding Model
FAISS Vector Database
Project Folder Structure
Installation Instructions
.env Configuration
How to Run Streamlit
Example Questions
Screenshots
Interview Explanation
Future Improvements
License & Disclaimer

I can create the complete README.md for your GitHub project based on the project you actually built, including the exact models and the 42-page/215-chunk results.

One correction I would make in the README: don't describe NVIDIA NIM as if you are running the NIM container locally. Your current project is using NVIDIA's hosted API endpoint through ChatNVIDIA/NVIDIAEmbeddings, while NIM also supports downloadable/self-hosted inference microservices. This distinction will make your README technically stronger.

Also, for screenshots, use the screenshot of your working Streamlit application showing:

Vector database is ready
PDF Pages: 42
Text Chunks: 215
Answer
Retrieved Documents

rather than screenshots of the terminal errors.

If you want, I can give you the 
ready-to-copy complete README.md now.

i want readme file.
🤖 NVIDIA NIM - PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with Python, LangChain, NVIDIA NIM, Meta Llama 3.1 70B Instruct, NVIDIA Nemotron embeddings, FAISS, and Streamlit.

The application allows users to ask questions about PDF documents stored in the us_census folder. Instead of asking the LLM to answer from its general knowledge, the application retrieves relevant information from the uploaded PDFs and provides that context to the LLM before generating the answer.

📌 1. Project Overview

This project demonstrates an end-to-end PDF Question Answering system using RAG.

The application currently processes two U.S. Census PDF documents:

p20-587.pdf
p25-1144.pdf

The application successfully loads:

42 PDF pages
215 text chunks

The chunks are converted into vector embeddings using NVIDIA Nemotron 3 Embed 1B and stored in a FAISS vector database.

When a user asks a question:

The question is received by Streamlit.
FAISS searches for the most relevant document chunks.
The retrieved chunks are added to the prompt.
Meta Llama 3.1 70B Instruct generates the answer.
The application displays the answer and retrieved source documents.
🏗️ 2. Architecture Diagram
                   
                    ┌──────────────────────┐
                    │    User / Browser    │
                    └──────────┬───────────┘
                               │
                               │ Question
                               ▼
                    ┌──────────────────────┐
                    │      Streamlit       │
                    │     Web Interface    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Question Query     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    FAISS Retriever   │
                    │  Similarity Search   │
                    └──────────┬───────────┘
                               │
                               │ Top Relevant
                               │ Chunks
                               ▼
        ┌────────────────────────────────────────────┐
        │              PDF Knowledge Base            │
        │                                            │
        │  PDF Documents                             │
        │       ↓                                    │
        │  PyPDFDirectoryLoader                      │
        │       ↓                                    │
        │  Text Splitting                            │
        │       ↓                                    │
        │  215 Text Chunks                           │
        │       ↓                                    │
        │  NVIDIA Nemotron 3 Embed 1B                │
        │       ↓                                    │
        │  FAISS Vector Database                     │
        └────────────────────┬───────────────────────┘
                             │
                             ▼
                    ┌──────────────────────┐
                    │ Retrieved Context    │
                    │ + User Question      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ NVIDIA NIM Endpoint  │
                    │                      │
                    │ Llama 3.1 70B        │
                    │ Instruct             │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Final Answer      │
                    └──────────────────────┘
🔄 3. RAG Workflow

The complete RAG pipeline consists of two major stages.

Stage 1 — Document Ingestion
PDF Documents
     ↓
PyPDFDirectoryLoader
     ↓
Document Pages
     ↓
RecursiveCharacterTextSplitter
     ↓
Text Chunks
     ↓
NVIDIA Nemotron Embeddings
     ↓
Vector Representations
     ↓
FAISS

The current dataset contains:

PDF Files       : 2
PDF Pages       : 42
Text Chunks     : 215
Vector Database : FAISS
Stage 2 — Question Answering
User Question
     ↓
Convert Question to Embedding
     ↓
FAISS Similarity Search
     ↓
Retrieve Relevant Chunks
     ↓
Build Context
     ↓
Send Context + Question to Llama 3.1 70B
     ↓
Generate Answer
     ↓
Display Answer + Sources
🛠️ 4. Technologies Used
Technology	Purpose
Python	Application development
Streamlit	Web interface
LangChain	RAG application framework
NVIDIA NIM	LLM/embedding inference endpoints
Meta Llama 3.1 70B Instruct	Answer generation
NVIDIA Nemotron 3 Embed 1B	Text embeddings
FAISS	Vector similarity search
PyPDFDirectoryLoader	PDF document loading
RecursiveCharacterTextSplitter	Document chunking
python-dotenv	Environment variable management
🚀 5. NVIDIA NIM

NVIDIA NIM provides inference microservices for deploying and accessing optimized AI models.

In this project, NVIDIA's hosted inference endpoints are accessed through the LangChain NVIDIA integration.

The application uses NVIDIA endpoints for:

LLM inference
Text embeddings

This allows the application to use NVIDIA-optimized models without requiring the project to locally run a large 70B model on the developer's machine.

Important distinction

This project uses NVIDIA's hosted API endpoints.

It does not require running a local NVIDIA NIM container with a dedicated GPU.

A production deployment could alternatively use downloadable NIM containers on appropriate NVIDIA GPU infrastructure.

🧠 6. Meta Llama 3.1 70B Instruct

The project uses:

meta/llama-3.1-70b-instruct

as the generation model.

It is responsible for generating the final answer based on:

User Question
      +
Retrieved Document Context
      ↓
Llama 3.1 70B
      ↓
Final Answer

The model is used for:

Natural language understanding
Question answering
Context-based generation
Text generation

The model is not directly responsible for searching the PDFs.

The retrieval is handled by FAISS.

🔢 7. NVIDIA Nemotron Embedding Model

The project uses:

nvidia/nemotron-3-embed-1b

for generating embeddings.

Embeddings convert text into numerical vector representations.

For example:

"Population growth in the United States"
                 ↓
        Embedding Model
                 ↓
       [0.12, -0.45, 0.78, ...]

The same embedding process is used for:

Document chunks
User queries

This allows FAISS to compare the query vector against document vectors and find semantically similar content.

Why embeddings are needed

A traditional keyword search might look for exact words.

Embedding-based retrieval can identify semantically related content even when the exact wording differs.

🗄️ 8. FAISS Vector Database

FAISS (Facebook AI Similarity Search) is used as the vector store.

The application stores the embeddings of the 215 document chunks in FAISS.

When the user asks a question:

Question
   ↓
Question Embedding
   ↓
FAISS Similarity Search
   ↓
Most Relevant Chunks

The application then provides the retrieved chunks to the LLM as context.

Why FAISS?

FAISS is useful for this project because it is:

Fast
Lightweight
Easy to use locally
Well suited for similarity search
Easy to integrate with LangChain
📁 9. Project Folder Structure
NVIDIA-NIM-PDF-RAG-Chatbot/
│
├── finalapp.py
│
├── app.py
│
├── requirements.txt
│
├── .gitignore
│
├── README.md
│
└── us_census/
    │
    ├── p20-587.pdf
    │
    └── p25-1144.pdf
Files

finalapp.py

Main Streamlit application containing the RAG pipeline.

app.py

Supporting/application code.

requirements.txt

Python dependencies required by the project.

us_census/

Directory containing the PDF knowledge base.

.env

Contains the NVIDIA API key.

.env is intentionally excluded from GitHub using .gitignore.

⚙️ 10. Installation Instructions

Clone the repository
git clone https://github.com/Anipireddy-Pavan/NVIDIA-NIM-PDF-RAG-Chatbot.git

Move into the project:
cd NVIDIA-NIM-PDF-RAG-Chatbot

Create virtual environment
On Windows:
python -m venv .venv

Activate it:
.venv\Scripts\activate

Install dependencies:
pip install -r requirements.txt

🔐 11. .env Configuration
Create a .env file in the project root:
NVIDIA_API_KEY=your_nvidia_api_key
Never commit your API key to GitHub.

The .gitignore contains:
.env
.venv/
__pycache__/
*.pyc
.streamlit/
.vscode/
.idea/
*.faiss
*.pkl


The application loads the API key using:
from dotenv import load_dotenv
load_dotenv()


🤖 NVIDIA NIM - PDF RAG Chatbot

Ask questions about the PDF documents stored in the us_cencus folder.

LLM: Meta Llama 3.1 70B Instruct
Embeddings: NVIDIA Embeddings
Vector Database: FAISS

No PDF documents were found in ./us_cencus

🔎 Ask a question about your documents:

Pasted code(2).py
Python
Pasted code(3).py
Python
Pasted code(4).py
Python

🎉 Successfully pushed to GitHub!

Your output confirms everything worked:

To https://github.com/Anipireddy-Pavan/NVIDIA-NIM-PDF-RAG-Chatbot.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.

Your repository is now here:

NVIDIA-NIM-PDF-RAG-Chatbot on GitHub

Current status
Git repository       ✅
main branch          ✅
Remote origin        ✅
Initial commit       ✅
GitHub push          ✅
.env protected       ✅
.venv protected      ✅
PDFs uploaded        ✅
RAG application      ✅
NVIDIA NIM           ✅
Llama 3.1 70B        ✅
FAISS                 ✅

And this:

nothing to commit, working tree clean

means your local project and GitHub are synchronized.

One thing I'd do next

Your repository currently doesn't appear to have a README.md. For a GenAI/AI Engineer interview portfolio, that's important.

I recommend adding a professional README containing:

Project overview
Architecture diagram
RAG workflow
Technologies used
NVIDIA NIM explanation
Llama 3.1 70B
Nemotron embedding model
FAISS
Project folder structure
Installation instructions
.env configuration
How to run Streamlit
Example questions
Screenshots
Interview explanation
Future improvements

Then:

git add README.md
git commit -m "Add project documentation"
git push

That would make the GitHub repository much more presentable to recruiters/interviewers.

Project overview
Architecture diagram
RAG workflow
Technologies used
NVIDIA NIM explanation
Llama 3.1 70B
Nemotron embedding model
FAISS
Project folder structure
Installation instructions
.env configuration
How to run Streamlit
Example questions
Screenshots
Interview explanation
Future improvements

Yes. I would make 17. License & Disclaimer the final section as well, because you're putting the project and Census PDFs on GitHub.

For your repository, use this structure:

Project Overview
Architecture Diagram
RAG Workflow
Technologies Used
NVIDIA NIM Explanation
Meta Llama 3.1 70B Instruct
NVIDIA Nemotron Embedding Model
FAISS Vector Database
Project Folder Structure
Installation Instructions
.env Configuration
How to Run Streamlit
Example Questions
Screenshots
Interview Explanation
Future Improvements
License & Disclaimer

I can create the complete README.md for your GitHub project based on the project you actually built, including the exact models and the 42-page/215-chunk results.

One correction I would make in the README: don't describe NVIDIA NIM as if you are running the NIM container locally. Your current project is using NVIDIA's hosted API endpoint through ChatNVIDIA/NVIDIAEmbeddings, while NIM also supports downloadable/self-hosted inference microservices. This distinction will make your README technically stronger.

Also, for screenshots, use the screenshot of your working Streamlit application showing:

Vector database is ready
PDF Pages: 42
Text Chunks: 215
Answer
Retrieved Documents

rather than screenshots of the terminal errors.

If you want, I can give you the 
ready-to-copy complete README.md now.

i want readme file.
🤖 NVIDIA NIM - PDF RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with Python, LangChain, NVIDIA NIM, Meta Llama 3.1 70B Instruct, NVIDIA Nemotron embeddings, FAISS, and Streamlit.

The application allows users to ask questions about PDF documents stored in the us_census folder. Instead of asking the LLM to answer from its general knowledge, the application retrieves relevant information from the uploaded PDFs and provides that context to the LLM before generating the answer.

📌 1. Project Overview

This project demonstrates an end-to-end PDF Question Answering system using RAG.

The application currently processes two U.S. Census PDF documents:

p20-587.pdf
p25-1144.pdf

The application successfully loads:

42 PDF pages
215 text chunks

The chunks are converted into vector embeddings using NVIDIA Nemotron 3 Embed 1B and stored in a FAISS vector database.

When a user asks a question:

The question is received by Streamlit.
FAISS searches for the most relevant document chunks.
The retrieved chunks are added to the prompt.
Meta Llama 3.1 70B Instruct generates the answer.
The application displays the answer and retrieved source documents.
🏗️ 2. Architecture Diagram
                  
                    ┌──────────────────────┐
                    │    User / Browser    │
                    └──────────┬───────────┘
                               │
                               │ Question
                               ▼
                    ┌──────────────────────┐
                    │      Streamlit       │
                    │     Web Interface    │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │   Question Query     │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    FAISS Retriever   │
                    │  Similarity Search   │
                    └──────────┬───────────┘
                               │
                               │ Top Relevant
                               │ Chunks
                               ▼
        ┌────────────────────────────────────────────┐
        │              PDF Knowledge Base             │
        │                                              │
        │  PDF Documents                              │
        │       ↓                                      │
        │  PyPDFDirectoryLoader                       │
        │       ↓                                      │
        │  Text Splitting                             │
        │       ↓                                      │
        │  215 Text Chunks                             │
        │       ↓                                      │
        │  NVIDIA Nemotron 3 Embed 1B                 │
        │       ↓                                      │
        │  FAISS Vector Database                       │
        └────────────────────┬───────────────────────┘
                             │
                             ▼
                    ┌──────────────────────┐
                    │ Retrieved Context    │
                    │ + User Question      │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │ NVIDIA NIM Endpoint  │
                    │                      │
                    │ Llama 3.1 70B        │
                    │ Instruct             │
                    └──────────┬───────────┘
                               │
                               ▼
                    ┌──────────────────────┐
                    │    Final Answer      │
                    └──────────────────────┘
🔄 3. RAG Workflow

The complete RAG pipeline consists of two major stages.

Stage 1 — Document Ingestion
PDF Documents
     ↓
PyPDFDirectoryLoader
     ↓
Document Pages
     ↓
RecursiveCharacterTextSplitter
     ↓
Text Chunks
     ↓
NVIDIA Nemotron Embeddings
     ↓
Vector Representations
     ↓
FAISS

The current dataset contains:

PDF Files       : 2
PDF Pages       : 42
Text Chunks     : 215
Vector Database : FAISS
Stage 2 — Question Answering
User Question
     ↓
Convert Question to Embedding
     ↓
FAISS Similarity Search
     ↓
Retrieve Relevant Chunks
     ↓
Build Context
     ↓
Send Context + Question to Llama 3.1 70B
     ↓
Generate Answer
     ↓
Display Answer + Sources
🛠️ 4. Technologies Used
Technology	Purpose
Python	Application development
Streamlit	Web interface
LangChain	RAG application framework
NVIDIA NIM	LLM/embedding inference endpoints
Meta Llama 3.1 70B Instruct	Answer generation
NVIDIA Nemotron 3 Embed 1B	Text embeddings
FAISS	Vector similarity search
PyPDFDirectoryLoader	PDF document loading
RecursiveCharacterTextSplitter	Document chunking
python-dotenv	Environment variable management
🚀 5. NVIDIA NIM

NVIDIA NIM provides inference microservices for deploying and accessing optimized AI models.

In this project, NVIDIA's hosted inference endpoints are accessed through the LangChain NVIDIA integration.

The application uses NVIDIA endpoints for:

LLM inference
Text embeddings

This allows the application to use NVIDIA-optimized models without requiring the project to locally run a large 70B model on the developer's machine.

Important distinction

This project uses NVIDIA's hosted API endpoints.

It does not require running a local NVIDIA NIM container with a dedicated GPU.

A production deployment could alternatively use downloadable NIM containers on appropriate NVIDIA GPU infrastructure.

🧠 6. Meta Llama 3.1 70B Instruct

The project uses:

meta/llama-3.1-70b-instruct

as the generation model.

It is responsible for generating the final answer based on:

User Question
      +
Retrieved Document Context
      ↓
Llama 3.1 70B
      ↓
Final Answer

The model is used for:

Natural language understanding
Question answering
Context-based generation
Text generation

The model is not directly responsible for searching the PDFs.

The retrieval is handled by FAISS.

🔢 7. NVIDIA Nemotron Embedding Model

The project uses:

nvidia/nemotron-3-embed-1b

for generating embeddings.

Embeddings convert text into numerical vector representations.

For example:

"Population growth in the United States"
                 ↓
        Embedding Model
                 ↓
       [0.12, -0.45, 0.78, ...]

The same embedding process is used for:

Document chunks
User queries

This allows FAISS to compare the query vector against document vectors and find semantically similar content.

Why embeddings are needed

A traditional keyword search might look for exact words.

Embedding-based retrieval can identify semantically related content even when the exact wording differs.

🗄️ 8. FAISS Vector Database

FAISS (Facebook AI Similarity Search) is used as the vector store.

The application stores the embeddings of the 215 document chunks in FAISS.

When the user asks a question:

Question
   ↓
Question Embedding
   ↓
FAISS Similarity Search
   ↓
Most Relevant Chunks

The application then provides the retrieved chunks to the LLM as context.

Why FAISS?

FAISS is useful for this project because it is:

Fast
Lightweight
Easy to use locally
Well suited for similarity search
Easy to integrate with LangChain
📁 9. Project Folder Structure
NVIDIA-NIM-PDF-RAG-Chatbot/
│
├── finalapp.py
│
├── app.py
│
├── requirements.txt
│
├── .gitignore
│
├── README.md
│
└── us_census/
    │
    ├── p20-587.pdf
    │
    └── p25-1144.pdf
Files

finalapp.py

Main Streamlit application containing the RAG pipeline.

app.py

Supporting/application code.

requirements.txt

Python dependencies required by the project.

us_census/

Directory containing the PDF knowledge base.

.env

Contains the NVIDIA API key.

.env is intentionally excluded from GitHub using .gitignore.

⚙️ 10. Installation Instructions
Clone the repository
git clone https://github.com/Anipireddy-Pavan/NVIDIA-NIM-PDF-RAG-Chatbot.git

Move into the project:

cd NVIDIA-NIM-PDF-RAG-Chatbot
Create virtual environment

On Windows:

python -m venv .venv

Activate it:

.venv\Scripts\activate
Install dependencies
pip install -r requirements.txt
🔐 11. .env Configuration

Create a .env file in the project root:

NVIDIA_API_KEY=your_nvidia_api_key

Example:

NVIDIA_API_KEY=nvapi-xxxxxxxxxxxxxxxx

Never commit your API key to GitHub.

The .gitignore contains:

.env
.venv/
__pycache__/
*.pyc
.streamlit/
.vscode/
.idea/
*.faiss
*.pkl

The application loads the API key using:

from dotenv import load_dotenv
load_dotenv()

▶️ 12. How to Run Streamlit
From the project directory:
python -m streamlit run finalapp.py
Streamlit will provide a local URL similar to:
http://localhost:8501


Open the URL in your browser.
Then:
Open the application.
Click Create / Load Vector Database.
Wait for the PDF documents to be processed.
Confirm that the vector database is ready.
Enter a question.
View the generated answer.
Review the retrieved documents.


❓ 13. Example Questions
You can ask questions related to the Census PDFs.
What is the projected population of the United States?
What factors affect future population projections?
How does fertility affect population projections?
What assumptions were made about international migration?
How is the working-age population expected to change?

The chatbot retrieves relevant passages from the PDF before generating the answer.


🖼️ 14. Screenshots
Add your Streamlit screenshots to the repository.

<img width="1754" height="840" alt="{CF1320DA-D95D-4C19-B90A-7BEEFB396FB1}" src="https://github.com/user-attachments/assets/c42e44db-6e48-4b9d-b038-6cec99c41195" />

screenshots/
│
├── chatbot-home.png
├── vector-database.png
└── rag-answer.png

Use the screenshot showing:

Vector database is ready
PDF Pages: 42
Text Chunks: 215

Answer
Retrieved Documents

This demonstrates that the complete RAG pipeline is functioning.

Architecture in one sentence
"FAISS handles retrieval, NVIDIA Nemotron handles embeddings, and Llama 3.1 70B handles generation."

#FLOW:
"I built a PDF-based RAG chatbot using LangChain, NVIDIA NIM, FAISS, and Streamlit. The application accepts PDF documents from a local directory and loads them using PyPDFDirectoryLoader. I split the documents into smaller chunks using RecursiveCharacterTextSplitter. In my current dataset, two PDFs resulted in 42 pages and 215 text chunks.

I then generated embeddings for those chunks using NVIDIA's Nemotron embedding model and stored the vectors in FAISS. When a user asks a question, I convert the query into an embedding and perform similarity search against FAISS to retrieve the most relevant chunks.

Those retrieved chunks are then passed as context along with the user's question to Meta Llama 3.1 70B Instruct through NVIDIA's inference endpoint. The model generates the final answer based on the retrieved context. Finally, the Streamlit interface displays both the answer and the retrieved source documents."


⭐ Key Project Highlights

✅ End-to-end PDF RAG application
✅ NVIDIA NIM integration
✅ Meta Llama 3.1 70B Instruct
✅ NVIDIA Nemotron 3 Embed 1B
✅ FAISS vector database
✅ LangChain
✅ Streamlit UI
✅ 42 PDF pages processed
✅ 215 text chunks created
✅ Semantic document retrieval
✅ Retrieved-source display
✅ Environment-variable based API-key management


👨‍💻 Author
Pavan Anipireddy

GitHub:
Anipireddy-Pavan

Project:
NVIDIA NIM PDF RAG Chatbot


















  












