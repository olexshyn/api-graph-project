
@echo off
REM run_demo.bat — double-click to prepare DB and start Flask server (Windows)

REM 1) ensure we are in the script directory
cd /d %~dp0

REM 2) create venv if missing
IF NOT EXIST ".venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv .venv
)

REM 3) activate venv
call .venv\Scripts\activate.bat

REM 4) install requirements (safe: pip will skip installed)
echo Installing requirements...
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

REM 5) create DB and seed
echo Creating database (if needed)...
python create_db.py

REM 6) start Flask app
echo Starting Flask app at http://127.0.0.1:5000 ...
python -m flask run --host=127.0.0.1 --port=5000

pause
