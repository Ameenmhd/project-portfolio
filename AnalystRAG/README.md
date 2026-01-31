# AnalystRAG
Multi-Source Blog & News Analysis using Vector Databases and LLMs

AnalystRAG is an application-level Retrieval-Augmented Generation (RAG) system designed to help analysts extract accurate, source-grounded answers from multiple blog or news URLs. It combines semantic search using a vector database with a large language model to answer user questions strictly based on the provided sources.

---

## 🚀 Key Features
- Ingests multiple blog or news URLs
- Splits and embeds content using sentence-transformer embeddings
- Stores embeddings in a FAISS vector database
- Uses a Gemini-based LLM to answer questions
- Displays answers along with their original sources
- Interactive web interface built with Streamlit

---

## 🧠 System Architecture (RAG Pipeline)

1. **URL Ingestion**
   - User provides blog/news URLs via the UI
   - Content is loaded using `UnstructuredURLLoader`

2. **Text Chunking**
   - Documents are split into overlapping chunks using `RecursiveCharacterTextSplitter`

3. **Embedding**
   - Text chunks are converted into embeddings using:
     - `sentence-transformers/all-MiniLM-L6-v2`

4. **Vector Storage**
   - Embeddings are stored locally in a FAISS vector index

5. **Retrieval-Augmented Generation**
   - Relevant chunks are retrieved via similarity search
   - Retrieved context is passed to a Gemini LLM
   - Final answers are generated with cited sources

---

## 🧩 Tech Stack

- **Frontend / UI**: Streamlit
- **LLM**: Google Gemini (`gemini-2.0-flash`)
- **Embeddings**: HuggingFace Sentence Transformers
- **Vector Database**: FAISS
- **Framework**: LangChain
- **Language**: Python

---

## 📁 Project Structure

```text
AnalystRAG/
├── app/
│   └── main.py              # Streamlit application entry point
│
├── notebooks/
│   └── Notebook.ipynb       # Experiments and prototyping
│
├── .env.example             # Environment variable template
├── .gitignore
├── requirements.txt
└── README.md
