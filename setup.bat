@echo off
echo ===================================
echo   RAG Document Q&A - First Time Setup
echo ===================================
echo.

py -3.11 -c "print('Python 3.11 found')" 2>nul
if errorlevel 1 (
    echo Python 3.11 was not found on this PC.
    echo.
    echo Please install it first from:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANT: During installation, check the box that says
    echo "Add python.exe to PATH" before clicking Install.
    echo.
    echo After installing, run this setup.bat again.
    pause
    exit /b
)

echo Python 3.11 found. Creating virtual environment...
py -3.11 -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing required packages... this may take a few minutes.
echo (The embedding model will also download the first time you run the app, about 90MB.)
pip install -r requirements.txt

echo.
echo ===================================
echo   Setup complete! Starting the app...
echo ===================================
streamlit run app.py

pause
