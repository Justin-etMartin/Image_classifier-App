#!/usr/bin/env bash

set -e  # stop on error

echo "🔧 Setting up virtual environment..."

# Create venv if it doesn't exist
if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

# Activate venv
source venv/bin/activate

echo "⬆️ Upgrading pip..."
pip install --upgrade pip

echo "📦 Installing dependencies..."
pip install -r requirements.txt

echo "✅ Setup complete!"
echo "👉 Run: source venv/bin/activate"