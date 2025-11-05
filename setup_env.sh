#!/usr/bin/env bash
set -e
echo "Creating venv and installing dependencies..."
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
echo "✅ Environment ready."
[ -f .env ] || cp env.example .env
echo "Now edit .env with your Azure endpoint and deployment names."
echo "Login with 'az login' before running the labs."
