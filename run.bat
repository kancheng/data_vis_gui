@echo off
REM Launch application script

echo ========================================
echo DataViz Desktop Analyzer
echo ========================================
echo.

REM Check if virtual environment exists
if not exist venv (
    echo [ERROR] Virtual environment does not exist!
    echo Please run setup_venv.bat first to setup the environment
    echo.
    pause
    exit /b 1
)

REM Activate virtual environment and run application
echo Starting application...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo [ERROR] Failed to activate virtual environment
    pause
    exit /b 1
)

REM Verify we're in virtual environment
where python | findstr /i "venv" >nul
if errorlevel 1 (
    echo [WARNING] May not be in virtual environment
    echo Please make sure setup_venv.bat was executed correctly
    pause
    exit /b 1
)

python app.py

REM Keep window open to view error messages if program exits
if errorlevel 1 (
    echo.
    echo [ERROR] Application execution failed
    pause
)
