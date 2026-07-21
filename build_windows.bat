@echo off
echo ============================================
echo MODIT EnglishBoard - Windows EXE Builder
echo MODIT Technologies - Offline Build
echo ============================================
echo.

REM Check Python
python --version
if %errorlevel% neq 0 (
    echo Python not found! Install Python 3.13+
    pause
    exit /b 1
)

echo Creating venv...
python -m venv venv
call venv\Scripts\activate.bat

echo Installing dependencies...
pip install --upgrade pip
pip install -r requirements.txt
pip install pyinstaller

echo Building EXE...
python build_exe.py

echo.
echo ============================================
echo BUILD COMPLETE!
echo Your .exe is at:
echo   dist\MODIT EnglishBoard\MODIT EnglishBoard.exe
echo.
echo To create installer, use Inno Setup or zip the folder.
echo ============================================
pause
