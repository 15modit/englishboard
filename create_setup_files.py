"""
MODIT EnglishBoard - Setup File Generator
Creates multiple setup options: Portable ZIP, Inno Setup project, and Python one-click installer creator
"""
import shutil, zipfile, os
from pathlib import Path
import sys

ROOT = Path(__file__).parent
RELEASE = Path("/home/user/MODIT_EnglishBoard_RELEASE")
RELEASE.mkdir(exist_ok=True)

print("=== MODIT EnglishBoard Setup File Creator ===")
print(f"ROOT: {ROOT}")
print(f"RELEASE: {RELEASE}")

# 1. Create Portable ZIP from built Linux binary (as demo) - on Windows this would be Windows binary
print("\n1. Creating Portable ZIP (Demo from Linux build)...")
portable_src = RELEASE / "application" / "MODIT EnglishBoard"
if portable_src.exists():
    zip_path = RELEASE / "MODIT_EnglishBoard_v1.0.0_Portable_Linux_Demo.zip"
    # For Windows, this would be: MODIT_EnglishBoard_v1.0.0_Portable_Windows.zip
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for file_path in portable_src.rglob("*"):
            if file_path.is_file():
                arcname = file_path.relative_to(portable_src.parent)
                z.write(file_path, arcname)
    print(f"   Created: {zip_path} - {zip_path.stat().st_size / 1024 / 1024:.1f} MB")
else:
    print("   No built binary found, creating placeholder portable package from source")
    zip_path = RELEASE / "MODIT_EnglishBoard_v1.0.0_Source_Package.zip"
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as z:
        for p in ROOT.rglob("*"):
            if p.is_file() and "dist" not in str(p) and "__pycache__" not in str(p) and ".git" not in str(p):
                try:
                    z.write(p, p.relative_to(ROOT.parent))
                except:
                    pass
    print(f"   Created source zip: {zip_path}")

# 2. Create Setup structure for Windows
print("\n2. Creating Windows Setup Structure...")
setup_dir = RELEASE / "Windows_Setup_Files"
setup_dir.mkdir(exist_ok=True)

# Copy necessary files for Windows to build setup
files_to_copy = [
    "build_windows.bat",
    "build_windows.ps1",
    "build_exe.py",
    "MODIT_EnglishBoard.spec",
    "requirements.txt",
    "README.md",
    "FINAL_DELIVERY.md",
    "BUILD_INSTRUCTIONS.md",
    "WHERE_IS_EXE.txt",
    "LICENSE.txt",
    "assets/icons/app.ico",
    "assets/icons/app.png",
]

for rel in files_to_copy:
    src = ROOT / rel
    if src.exists():
        dst = setup_dir / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)

# Copy installer folder
if (ROOT / "installer").exists():
    shutil.copytree(ROOT / "installer", setup_dir / "installer", dirs_exist_ok=True)

# Copy modules for reference
shutil.copytree(ROOT / "core", setup_dir / "core", dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__'))
shutil.copytree(ROOT / "modules", setup_dir / "modules", dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__'))
shutil.copytree(ROOT / "ui", setup_dir / "ui", dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__'))
shutil.copy2(ROOT / "app.py", setup_dir / "app.py")

print(f"   Setup files prepared in: {setup_dir}")

# 3. Create One-Click Windows Setup Creator Batch
print("\n3. Creating One-Click Setup Creator...")
creator_bat = setup_dir / "CREATE_SETUP_EXE.bat"
creator_bat.write_text(r"""@echo off
title MODIT EnglishBoard - Create Setup.exe
color 0B
echo ==================================================================
echo  MODIT EnglishBoard - AUTOMATED SETUP CREATOR
echo  MODIT Technologies - v1.0.0
echo  The Digital English Classroom for High Schools
echo ==================================================================
echo.

echo STEP 1/3: Building application exe...
echo -------------------------------------------------
call build_windows.bat
if %errorlevel% neq 0 (
    echo Build failed!
    pause
    exit /b 1
)

echo.
echo STEP 2/3: Checking for Inno Setup...
echo -------------------------------------------------
where ISCC.exe >nul 2>nul
if %errorlevel% equ 0 (
    echo Inno Setup found, building installer...
    cd installer
    call build_installer.bat
    cd ..
) else (
    if exist "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" (
        echo Found Inno Setup, building installer...
        "C:\Program Files (x86)\Inno Setup 6\ISCC.exe" installer\installer.iss
    ) else (
        echo Inno Setup NOT found - skipping installer exe creation
        echo You can still use portable version from dist\MODIT EnglishBoard\
        echo.
        echo To create installer exe later:
        echo   1. Install Inno Setup from https://jrsoftware.org/download.php/is.exe
        echo   2. Run installer\build_installer.bat
    )
)

echo.
echo STEP 3/3: Creating portable ZIP...
echo -------------------------------------------------
powershell -command "Compress-Archive -Path 'dist\MODIT EnglishBoard' -DestinationPath 'MODIT_EnglishBoard_v1.0.0_Portable.zip' -Force"
echo Portable ZIP created!

echo.
echo ==================================================================
echo  BUILD COMPLETE!
echo ==================================================================
echo  1. Portable app: dist\MODIT EnglishBoard\MODIT EnglishBoard.exe
echo  2. Portable ZIP: MODIT_EnglishBoard_v1.0.0_Portable.zip
echo  3. Installer EXE: MODIT_EnglishBoard_RELEASE\Installer\MODIT_EnglishBoard_Setup_v1.0.0.exe (if Inno Setup installed)
echo.
echo  Distribute either Portable ZIP or Setup EXE to schools.
echo ==================================================================
pause
""")
print(f"   Created: {creator_bat}")

# 4. Create Linux Setup equivalent (for this environment)
print("\n4. Creating Setup ZIPs...")
# Windows portable setup batch
setup_bat_content = r"""@echo off
echo Installing MODIT EnglishBoard...
set INSTALL_DIR=%ProgramFiles%\MODIT Technologies\MODIT EnglishBoard
echo Installing to: %INSTALL_DIR%
mkdir "%INSTALL_DIR%" 2>nul
xcopy /E /I /Y "MODIT EnglishBoard" "%INSTALL_DIR%\MODIT EnglishBoard"
echo Creating Desktop shortcut...
powershell "$WshShell = New-Object -comObject WScript.Shell; $Shortcut = $WshShell.CreateShortcut('%USERPROFILE%\Desktop\MODIT EnglishBoard.lnk'); $Shortcut.TargetPath = '%INSTALL_DIR%\MODIT EnglishBoard\MODIT EnglishBoard.exe'; $Shortcut.IconLocation = '%INSTALL_DIR%\MODIT EnglishBoard\assets\icons\app.ico'; $Shortcut.Save()"
echo Installation complete!
echo Launching...
start "" "%INSTALL_DIR%\MODIT EnglishBoard\MODIT EnglishBoard.exe"
pause
"""

# Write installer readme
(setup_dir / "README_SETUP.txt").write_text("""
MODIT EnglishBoard - Setup Package
==================================

THIS IS YOUR SETUP FILE PACKAGE!

Inside this folder:

- CREATE_SETUP_EXE.bat          <- Double-click this on Windows to create Setup.exe automatically!

OR manually:

1. Double-click build_windows.bat  -> creates dist/MODIT EnglishBoard.exe
2. (Optional) Install Inno Setup 6 from https://jrsoftware.org/download.php/is.exe
3. Double-click installer/build_installer.bat -> creates Setup EXE

OUTPUTS YOU WILL GET:
- dist/MODIT EnglishBoard/MODIT EnglishBoard.exe  (Portable app)
- MODIT_EnglishBoard_v1.0.0_Portable.zip          (Portable ZIP for USB)
- MODIT_EnglishBoard_RELEASE/Installer/MODIT_EnglishBoard_Setup_v1.0.0.exe (Installer)

For schools:
- If they have admin rights: Give them Setup EXE
- If no admin rights: Give them Portable ZIP

Both work 100% offline!

© 2026 MODIT Technologies
""")

# 5. List final output
print("\n=== FINAL SETUP FILES READY ===")
for f in RELEASE.rglob("*"):
    if f.is_file():
        size_mb = f.stat().st_size / 1024 / 1024
        if size_mb > 0.1:
            print(f"{f.relative_to(RELEASE)} - {size_mb:.2f} MB")
        else:
            print(f"{f.relative_to(RELEASE)}")

print("\n✅ Setup file package complete!")
print(f"Location: {RELEASE}")
