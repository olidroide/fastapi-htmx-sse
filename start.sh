#!/bin/bash
# Script to install dependencies and start the FastAPI application

echo "Installing dependencies..."
uv pip install -e .

echo "Starting the FastAPI application..."
uvicorn app.main:app --reload