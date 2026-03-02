#!/bin/bash
# Local development setup script

echo "🐝 Bee Aura Tech - ERP Voice Support Setup"
echo "=========================================="

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "🔌 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "⬇️  Installing dependencies..."
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "⚠️  Creating .env from example..."
    cp .env.example .env
    echo "📝 Please edit .env and add your GROQ_API_KEY"
else
    echo "✅ .env already exists"
fi

echo ""
echo "✨ Setup complete!"
echo ""
echo "Next steps:"
echo "1. Edit .env and add your Groq API key"
echo "2. Run: streamlit run app.py"
echo ""
