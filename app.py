# Document Q&A Chatbot using RAG - Minor Project
# Name: Amit Kalaliya | Roll No: AIML-A6/May-9912 | Batch: May 2026
# Upload a PDF and ask questions. The answer comes only from the PDF content.

import streamlit as st
import tempfile
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains import RetrievalQA
from langchain_groq import ChatGroq

st.title("📄 Document Q&A Chatbot")
st.write("Upload a PDF, then ask questions about it.")

api_key = st.text_input("Enter your Groq API Key:", type="password")
st.caption("Get a free key at https://console.groq.com")

pdf_file = st.file_uploader("Upload your PDF", type="pdf")

# process the pdf only once and save the result in session_state
if pdf_file and "db" not in st.session_state:
    with st.spinner("Reading your PDF..."):

        # save uploaded pdf to a temp file so PyPDFLoader can read it
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as f:
            f.write(pdf_file.read())
            temp_path = f.name

        # load pdf text, page by page
        loader = PyPDFLoader(temp_path)
        pages = loader.load()

        # split text into small chunks (LLMs work better on small pieces)
        splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        chunks = splitter.split_documents(pages)

        # turn chunks into embeddings (free huggingface model, no api key needed)
        embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

        # store embeddings in FAISS so we can search them later
        st.session_state.db = FAISS.from_documents(chunks, embeddings)

    st.success("PDF processed! Ask a question below.")

# question and answer section
if "db" in st.session_state:
    question = st.text_input("Ask a question about the PDF:")

    if st.button("Get Answer"):
        if not api_key:
            st.warning("Please enter your Groq API key first.")
        elif not question:
            st.warning("Please type a question.")
        else:
            with st.spinner("Searching the document..."):
                llm = ChatGroq(api_key=api_key, model_name="llama-3.1-8b-instant")

                # RetrievalQA finds the most relevant chunks, then asks the LLM
                qa = RetrievalQA.from_chain_type(
                    llm=llm,
                    retriever=st.session_state.db.as_retriever(search_kwargs={"k": 3})
                )

                answer = qa.run(question)
                st.write("**Answer:**", answer)
