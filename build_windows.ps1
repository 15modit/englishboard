Write-Host "MODIT EnglishBoard - Windows EXE Builder" -ForegroundColor Cyan
Write-Host "MODIT Technologies" -ForegroundColor Blue

python --version
if ($LASTEXITCODE -ne 0) { Write-Error "Python not found"; exit 1 }

python -m venv venv
.\venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
pip install pyinstaller
python build_exe.py

Write-Host "`nBuild complete! EXE at dist/MODIT EnglishBoard/MODIT EnglishBoard.exe" -ForegroundColor Green
