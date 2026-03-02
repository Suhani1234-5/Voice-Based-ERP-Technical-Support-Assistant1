@echo off
REM Local development setup script for Windows

echo 🐝 Bee Aura Tech - ERP Voice Support Setup
echo ==========================================

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔌 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo ⬇️  Installing dependencies...
pip install -r requirements.txt

REM Create .env file if it doesn't exist
if not exist .env (
    echo ⚠️  Creating .env from example...
    copy .env.example .env
    echo 📝 Please edit .env and add your GROQ_API_KEY
) else (
    echo ✅ .env already exists
)

echo.
echo ✨ Setup complete!
echo.
echo Next steps:
echo 1. Edit .env and add your Groq API key
echo 2. Run: streamlit run app.py
echo.
pause
