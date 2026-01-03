#!/bin/bash
# Setup virtual environment script (Linux/Mac)

echo "========================================"
echo "DataViz Desktop Analyzer - Environment Setup"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python3 not found. Please install Python 3.8 or higher."
    exit 1
fi

echo "[1/3] Checking Python version..."
python3 --version
echo ""

# Create virtual environment
if [ -d "venv" ]; then
    echo "[WARNING] venv directory already exists. Recreate? (y/n)"
    read -r choice
    if [ "$choice" = "y" ] || [ "$choice" = "Y" ]; then
        echo "Removing old venv directory..."
        rm -rf venv
        echo "[2/3] Creating virtual environment..."
        python3 -m venv venv
        if [ $? -ne 0 ]; then
            echo "[ERROR] Failed to create virtual environment"
            exit 1
        fi
        echo "[SUCCESS] Virtual environment created"
        echo ""
    else
        echo "Using existing venv directory"
        echo ""
    fi
else
    echo "[2/3] Creating virtual environment..."
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to create virtual environment"
        exit 1
    fi
    echo "[SUCCESS] Virtual environment created"
    echo ""
fi

echo "[3/3] Installing dependencies..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate virtual environment"
    exit 1
fi

# Verify we're in virtual environment
if [[ "$VIRTUAL_ENV" != *"venv"* ]]; then
    echo "[WARNING] May not be in virtual environment, please verify"
fi

echo "Upgrading pip..."
python -m pip install --upgrade pip
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to upgrade pip"
    exit 1
fi

echo "Installing dependencies..."
pip install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install dependencies"
    exit 1
fi

# Verify PyQt6 installation
if pip show pyqt6 > /dev/null 2>&1; then
    echo "[SUCCESS] PyQt6 installed"
else
    echo "[WARNING] PyQt6 may not be installed correctly, please check"
fi

echo ""
echo "========================================"
echo "[COMPLETE] Environment setup finished!"
echo "========================================"
echo ""
echo "Usage:"
echo "  1. Run ./run.sh to start the application"
echo "  2. Or manually: source venv/bin/activate then python app.py"
echo ""
