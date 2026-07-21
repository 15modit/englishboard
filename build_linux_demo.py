"""Build Linux demo binary to prove packaging works - output to persistent folder"""
import PyInstaller.__main__
import os
from pathlib import Path

ROOT = Path(__file__).parent
OUTPUT_ROOT = Path("/home/user/MODIT_EnglishBoard_RELEASE")
OUTPUT_ROOT.mkdir(exist_ok=True)

# Use non-excluded names
dist_path = OUTPUT_ROOT / "application"
work_path = OUTPUT_ROOT / "temp_work"
spec_path = OUTPUT_ROOT

icon_path = ROOT / "assets" / "icons" / "app.png"  # png works on Linux

print(f"Building to: {dist_path}")

args = [
    "app.py",
    f"--name=MODIT EnglishBoard",
    "--windowed",
    "--onedir",
    "--clean",
    f"--distpath={dist_path}",
    f"--workpath={work_path}",
    f"--specpath={spec_path}",
    "--noconfirm",
    "--hidden-import=sqlalchemy",
    "--hidden-import=sqlalchemy.sql.default_comparator",
    "--hidden-import=reportlab",
    "--hidden-import=docx",
    "--hidden-import=PIL",
    f"--add-data={ROOT / 'assets'}:assets",
]

if icon_path.exists():
    # icon must be ico on Windows, but we try
    pass

args.append("--collect-all=PySide6")

print("Args:", args)
PyInstaller.__main__.run(args)

print("\n=== BUILD DONE ===")
# List output
import subprocess, pathlib
for p in pathlib.Path(dist_path).rglob("*"):
    if p.is_file():
        print(f"{p} - {p.stat().st_size / 1024 / 1024:.2f} MB")
