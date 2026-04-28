@echo off
echo Setting up virtual environment...

if not exist venv (
    python -m venv venv
)

call venv\Scripts\activate

echo Upgrading pip...
pip install --upgrade pip

echo Installing dependencies...
pip install -r requirements.txt

echo Setup complete!