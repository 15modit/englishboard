@echo off
echo ===============================================
echo MODIT EnglishBoard - Setup Builder
echo Building Windows Installer EXE
echo ===============================================

REM Check if dist folder exists (must build exe first)
if not exist "..\dist\MODIT EnglishBoard\MODIT EnglishBoard.exe" (
    echo [ERROR] Windows exe not found!
    echo You must first build the exe using build_windows.bat
    echo Expected: dist\MODIT EnglishBoard\MODIT EnglishBoard.exe
    echo.
    echo Running build_windows.bat now...
    call ..\build_windows.bat
)

REM Check Inno Setup
where ISCC.exe >nul 2>nul
if %errorlevel% neq 0 (
    echo Checking Program Files...
    if exist "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" (
        set ISCC="C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
    ) else if exist "C:\Program Files\Inno Setup 6\ISCC.exe" (
        set ISCC="C:\Program Files\Inno Setup 6\ISCC.exe"
    ) else (
        echo [ERROR] Inno Setup 6 not found!
        echo Download from: https://jrsoftware.org/download.php/is.exe
        echo Install it, then run this again.
        pause
        exit /b 1
    )
) else (
    set ISCC=ISCC.exe
)

echo Found Inno Setup: %ISCC%
echo Compiling setup...

%ISCC% installer.iss

if %errorlevel% equ 0 (
    echo.
    echo ===============================================
    echo SETUP BUILD SUCCESS!
    echo Your installer is at:
    echo   MODIT_EnglishBoard_RELEASE\Installer\MODIT_EnglishBoard_Setup_v1.0.0.exe
    echo.
    echo You can distribute this single Setup EXE to schools.
    echo Schools just double-click to install!
    echo ===============================================
) else (
    echo BUILD FAILED!
)

pause
