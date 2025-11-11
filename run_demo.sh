#!/usr/bin/env bash
# run_demo.sh — prepare venv, install deps, create DB, start server (Unix)

set -e

# change to script directory
cd "$(dirname "$0")"

VENV_DIR=".venv"

if [ ! -d "$VENV_DIR" ]; then
  echo "Creating virtual environment..."
  python3 -m venv "$VENV_DIR"
fi

# activate
source "$VENV_DIR/bin/activate"

# install requirements
echo "Installing requirements..."
pip install --upgrade pip
pip install -r requirements.txt

# create DB and seed
echo "Creating database..."
python create_db.py

# start app
echo "Starting Flask app at http://127.0.0.1:5000 ..."
flask run --host=127.0.0.1 --port=5000
