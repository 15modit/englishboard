# MODIT EnglishBoard - Where is the .EXE?

## Short Answer
**The .exe file doesn't exist yet because it must be BUILT on Windows.**

This project is the full source code. PyInstaller creates the .exe from the source.

After you build on a Windows PC, you will find:

```
dist/
  MODIT EnglishBoard/
    MODIT EnglishBoard.exe    <-- THIS IS YOUR EXE
    _internal/                (dependencies)
    assets/
    data/
```

If you used `--onefile` mode:
```
dist/
  MODIT EnglishBoard.exe      <-- Single file ~150-250MB
```

---

## How to Generate .EXE on Windows (3 Steps)

### Method 1: Double-click (Easiest)
On Windows 10/11 with Python 3.13 installed:
1. Extract `MODIT_EnglishBoard` folder to `C:\`
2. Double-click `build_windows.bat`
3. Wait 3-5 minutes. EXE will appear in `dist\MODIT EnglishBoard\`

### Method 2: PowerShell
```powershell
.\build_windows.ps1
```

### Method 3: Manual
```batch
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip install pyinstaller
python build_exe.py
```

---

## Why Can't I See .EXE Here?

- This environment is Linux (Ubuntu). PyInstaller on Linux creates a **Linux binary**, not a Windows .exe
- Windows .exe can ONLY be built on Windows (or via Wine)
- That's normal for Python desktop apps

We have included:
- ✅ `build_exe.py` - Cross-platform build script
- ✅ `MODIT_EnglishBoard.spec` - PyInstaller spec
- ✅ `build_windows.bat` / `build_windows.ps1` - One-click builders
- ✅ Icon files `assets/icons/app.ico`

---

## What You Have Right Now

You have **complete production-ready source code**:
- 11 teaching modules
- Whiteboard engine with .meb format
- Offline database with 10 grammar topics, 11+ vocab, literature, etc.
- Light/Dark themes
- PDF/DOCX export

To run WITHOUT building exe:
```batch
pip install -r requirements.txt
python app.py
```

---

## Creating Installer for Distribution

After you get EXE, create installer using:

**Inno Setup Script Example** (`installer.iss`):
```
[Setup]
AppName=MODIT EnglishBoard
AppVersion=1.0
DefaultDirName={pf}\MODIT Technologies\EnglishBoard
OutputDir=installer
OutputBaseFilename=MODIT_EnglishBoard_Setup

[Files]
Source: "dist\MODIT EnglishBoard\*"; DestDir: "{app}"; Flags: recursesubdirs
```

Then schools can install via setup.exe.

---

## Quick Test - Build Linux Binary Now?

If you want to test the build process now in this environment, run:
```bash
pip install PySide6 pyinstaller
python build_exe.py
```
It will create `dist/MODIT EnglishBoard/` binary (Linux). Windows will be similar.

© 2026 MODIT Technologies
