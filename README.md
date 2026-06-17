# 📄 Document Q&A Chatbot using RAG

Minor Project | AI/ML Internship | Amit Kalaliya | Roll No: AIML-A6/May-9912 | Batch: May 2026

## What this project does

Upload any PDF, and ask questions about it. The chatbot only answers based on the content of your document, not from general AI knowledge. This is done using a technique called RAG (Retrieval Augmented Generation).

## Tech Stack

- Python
- LangChain
- Streamlit
- FAISS (vector database)
- HuggingFace (free embeddings)
- Groq API (free LLM)

## Project Structure

```
project2_rag_chatbot/
├── app.py              # Main RAG chatbot code
├── requirements.txt    # Python packages needed
├── setup.bat           # Double-click for first-time automatic setup
├── run.bat             # Double-click to run the app after setup
└── README.md           # This file
```

## Easiest Way to Run (Recommended)

Just double-click **`setup.bat`** inside this folder. It will automatically:
- Check for Python 3.11 (and tell you where to get it if missing)
- Create a virtual environment
- Install all required packages
- Launch the app

After the first time, you can just double-click **`run.bat`** to start the app again (faster, since it skips reinstalling packages).

Note: This uses Python 3.11 specifically, even if you have a newer version like 3.14 installed. Heavier packages like FAISS and sentence-transformers don't yet have ready-made installers for the newest Python versions, which causes install errors. Python 3.11 avoids this completely.

---

## Manual Setup (if you prefer doing it yourself)

### 1. Get a free Groq API key
Go to https://console.groq.com, sign up for free, and create an API key.

### 2. Open a terminal in this folder
Make sure you're inside the `project2_rag_chatbot` folder before running any commands.

### 3. (Recommended) Create a virtual environment
```
python -m venv venv
venv\Scripts\activate        (Windows)
source venv/bin/activate     (Mac/Linux)
```

### 4. Install the required packages
```
pip install -r requirements.txt
```
Note: the embedding model (~90MB) downloads automatically the first time you run the app. This is normal and only happens once.

### 5. Run the app
```
streamlit run app.py
```

### 6. Use it
- Paste your Groq API key in the box at the top
- Upload any PDF
- Wait for "PDF processed!" message
- Type a question and click "Get Answer"

## How RAG works (simple version)

1. Your PDF text is split into small chunks
2. Each chunk is converted into a vector (embedding) using a free HuggingFace model
3. All vectors are stored in FAISS
4. When you ask a question, FAISS finds the most relevant chunks
5. Those chunks + your question are sent to the Groq LLM
6. The LLM answers using only that information

## GitHub Setup

```
git init
git add .
git commit -m "Initial commit - RAG document Q&A chatbot"
git remote add origin https://github.com/YOUR_USERNAME/rag-document-qa.git
git push -u origin main
```

⚠️ Do not upload your API key to GitHub. Only paste it directly into the app when running it locally.

## References

- LangChain RAG Docs: https://python.langchain.com/docs/use_cases/question_answering
- FAISS: https://faiss.ai
- HuggingFace Sentence Transformers: https://www.sbert.net
- Groq API Docs: https://console.groq.com/docs
