#!/bin/bash
# Launch application script (Linux/Mac)

echo "========================================"
echo "DataViz Desktop Analyzer"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "[ERROR] Virtual environment does not exist!"
    echo "Please run ./setup_venv.sh first to setup the environment"
    echo ""
    exit 1
fi

# Activate virtual environment and run application
echo "Starting application..."
source venv/bin/activate
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to activate virtual environment"
    exit 1
fi

# Verify we're in virtual environment
if [[ "$VIRTUAL_ENV" != *"venv"* ]]; then
    echo "[WARNING] May not be in virtual environment"
    echo "Please make sure ./setup_venv.sh was executed correctly"
    exit 1
fi

python app.py

# Check execution result
if [ $? -ne 0 ]; then
    echo ""
    echo "[ERROR] Application execution failed"
fi
