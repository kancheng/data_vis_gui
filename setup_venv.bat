@echo off
REM Setup virtual environment for DataViz Desktop Analyzer

echo ========================================
echo DataViz Desktop Analyzer - Environment Setup
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

echo [1/3] Checking Python version...
python --version
echo.

REM Create virtual environment
if exist venv (
    echo [WARNING] venv directory already exists. Recreate? (Y/N)
    set /p choice=
    if /i "%choice%"=="Y" (
        echo Removing old venv directory...
        rmdir /s /q venv
        echo [2/3] Creating virtual environment...
        python -m venv venv
        if errorlevel 1 (
            echo [ERROR] Failed to create virtual environment
            pause
            exit /b 1
        )
        echo [SUCCESS] Virtual environment created
        echo.
    ) else (
        echo Using existing venv directory
        echo.
    )
) else (
    echo [2/3] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo [ERROR] Failed to create virtual environment
        pause
        exit /b 1
    )
    echo [SUCCESS] Virtual environment created
    echo.
)

echo [3/3] Installing dependencies...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)

REM Verify we're in virtual environment
where python | findstr /i "venv" >nul
if errorlevel 1 (
    echo [WARNING] May not be in virtual environment, please verify
)

echo Upgrading pip...
python -m pip install --upgrade pip
if errorlevel 1 (
    echo [ERROR] Failed to upgrade pip
    pause
    exit /b 1
)

echo Installing dependencies...
pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)

REM Verify PyQt6 installation
pip show pyqt6 >nul 2>&1
if errorlevel 1 (
    echo [WARNING] PyQt6 may not be installed correctly, please check
) else (
    echo [SUCCESS] PyQt6 installed
)
echo.
echo ========================================
echo [COMPLETE] Environment setup finished!
echo ========================================
echo.
echo Usage:
echo   1. Run run.bat to start the application
echo   2. Or manually: venv\Scripts\activate then python app.py
echo.
pause
