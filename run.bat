@echo off
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)
call venv\Scripts\activate
echo Installing libraries (first time only)...
pip install -r requirements.txt
echo.
echo Starting AirViz at http://127.0.0.1:5000
python app.py
pause
