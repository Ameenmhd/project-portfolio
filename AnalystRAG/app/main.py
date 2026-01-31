import os
import sys
import streamlit as st
import time
from langchain.vectorstores import FAISS
from langchain.document_loaders import UnstructuredURLLoader
from typing import List, Optional
import google.generativeai as genai
from langchain.embeddings import HuggingFaceEmbeddings
from langchain_core.language_models import LLM
from langchain.text_splitter import RecursiveCharacterTextSplitter
from dotenv import load_dotenv
from langchain.chains import RetrievalQAWithSourcesChain

# Load environment variables
load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

print(sys.executable)

# LLM setup
class GeminiLLM(LLM):
    model: str = "gemini-2.0-flash"
    temperature: float = 0.7

    def _call(self, prompt: str, stop: Optional[List[str]] = None) -> str:
        model = genai.GenerativeModel(self.model)
        response = model.generate_content(prompt)
        return response.text.strip()

    @property
    def _llm_type(self) -> str:
        return "custom_gemini"

llm = GeminiLLM()
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# UI
st.title("Online News Research")
urls = []
st.sidebar.title("News URLs")
for i in range(2):
    url = st.sidebar.text_input(f"URL {i+1}")
    urls.append(url)

process = st.sidebar.button("Process")
main_placeholder = st.empty()

if process:
    main_placeholder.text("Data Loading Started...")
    loader = UnstructuredURLLoader(urls=[u for u in urls if u])
    data = loader.load()

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    main_placeholder.text("Text Splitting Started...")
    docs = text_splitter.split_documents(data)

    main_placeholder.text("Embedding Vector Started Building...")
    vectorindex = FAISS.from_documents(docs, embeddings)
    vectorindex.save_local("faiss_index")
    time.sleep(2)

query = st.text_input("Question:")
if query:
    if os.path.exists("faiss_index"):
        vectorindex = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
        chain = RetrievalQAWithSourcesChain.from_llm(llm=llm, retriever=vectorindex.as_retriever())
        res = chain({"question": query}, return_only_outputs=True)
        st.header("Answer")
        st.write(res["answer"])

        source=res.get("sources","")
        if source:
            st.subheader("Sources:")
            Sources_list=source.split("\n")
            for sr in Sources_list:
                st.write(sr)
