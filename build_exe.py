"""
MODIT EnglishBoard - Build Script for Windows .exe
Uses PyInstaller to package offline desktop app
"""
import PyInstaller.__main__
import os
from pathlib import Path

ROOT = Path(__file__).parent

icon_path = ROOT / "assets" / "icons" / "app.ico"
# fallback to png icon if ico missing
if not icon_path.exists():
    icon_path = ROOT / "assets" / "icons" / "app.png"
    if not icon_path.exists():
        icon_path = None

args = [
    "app.py",
    f"--name=MODIT EnglishBoard",
    "--windowed",
    "--onedir",  # use onedir for faster start and easier resource access; use --onefile for single exe
    "--clean",
    f"--distpath={ROOT / 'dist'}",
    f"--workpath={ROOT / 'build'}",
    f"--specpath={ROOT}",
    "--noconfirm",
    # hidden imports
    "--hidden-import=sqlalchemy",
    "--hidden-import=sqlalchemy.sql.default_comparator",
    "--hidden-import=reportlab",
    "--hidden-import=docx",
    "--hidden-import=PIL",
    "--hidden-import=PySide6.QtMultimedia",
    # collect all
    f"--add-data={ROOT / 'assets'}:assets" if os.name != 'nt' else f"--add-data={ROOT / 'assets'};assets",
    f"--add-data={ROOT / 'templates'}:templates" if os.name != 'nt' else f"--add-data={ROOT / 'templates'};templates",
    f"--add-data={ROOT / 'data'}:data" if os.name != 'nt' else f"--add-data={ROOT / 'data'};data",
]

if icon_path:
    args.append(f"--icon={icon_path}")

# Optimize
args.append("--collect-all=PySide6")
args.append("--collect-all=reportlab")

print("Building with args:", args)
PyInstaller.__main__.run(args)

print("\n=== BUILD COMPLETE ===")
print(f"Output folder: {ROOT / 'dist' / 'MODIT EnglishBoard'}")
if os.name == 'nt':
    print(f"EXE path: {ROOT / 'dist' / 'MODIT EnglishBoard' / 'MODIT EnglishBoard.exe'}")
else:
    print(f"Linux binary at: {ROOT / 'dist' / 'MODIT EnglishBoard' / 'MODIT EnglishBoard'}")
    print("NOTE: To create Windows .exe, run this script on Windows PC with Python 3.13+")
