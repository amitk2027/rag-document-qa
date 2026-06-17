@echo off
echo Starting RAG Document Q&A...
call venv\Scripts\activate.bat
streamlit run app.py
pause
