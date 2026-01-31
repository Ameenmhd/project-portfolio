# RAGEmailGenerator
Job Description–Driven Personalized Cold Email Generator using RAG

RAGEmailGenerator is an application-level Retrieval-Augmented Generation (RAG) system that automatically generates personalized cold emails for job opportunities. It reads a job description directly from a company’s careers page URL, extracts job requirements, retrieves relevant portfolio links from a structured CSV knowledge base, and generates a tailored outreach email using an LLM.

This project demonstrates a real-world use of RAG beyond Q&A — combining web scraping, structured data retrieval, and controlled text generation.

---

## 🚀 Key Features
- Reads job descriptions directly from URLs
- Extracts structured job details using an LLM
- Uses a CSV-based portfolio as a knowledge base
- Retrieves relevant portfolio links using vector search
- Generates personalized cold emails grounded in retrieved data
- Interactive Streamlit web application

---

## 🧠 System Architecture (RAG Flow)

1. **Job Description Ingestion**
   - User provides a careers/job posting URL
   - Page content is loaded using `WebBaseLoader`
   - Raw HTML is cleaned and normalized

2. **Job Extraction**
   - An LLM extracts structured job data:
     - role
     - experience
     - skills
     - description
   - Output is strictly parsed as JSON

3. **Portfolio Retrieval (RAG)**
   - Portfolio data is stored in a CSV file
   - Tech stack entries are embedded and stored in ChromaDB
   - Relevant portfolio links are retrieved based on job skills

4. **Email Generation**
   - Retrieved portfolio links + job details are injected into a prompt
   - The LLM generates a professional, personalized cold email
   - No hallucinated links or unsupported claims

---

## 🧩 Tech Stack

- **Frontend**: Streamlit
- **LLM**: LLaMA 3 (via Groq)
- **Vector Store**: ChromaDB
- **Framework**: LangChain
- **Data Source**: CSV (portfolio links & tech stack)
- **Language**: Python

---

## 📁 Project Structure

```text
RAGEmailGenerator/
├── app/
│   ├── main.py           # Streamlit app entry point
│   ├── chains.py         # Job extraction & email generation chains
│   ├── portfolio.py      # Portfolio CSV loading & vector search
│   └── utils.py          # Text cleaning utilities
│
├── data/
│   └── my_portfolio.csv  # Demo portfolio data
│
├── notebooks/
│   └── Email_generator.ipynb
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
