Write-Host "MODIT EnglishBoard - Setup Builder" -ForegroundColor Cyan

# Check dist
if (-not (Test-Path "..\dist\MODIT EnglishBoard\MODIT EnglishBoard.exe")) {
    Write-Warning "Exe not found, building first..."
    & "..\build_windows.bat"
}

$ISCC = $null
if (Get-Command ISCC.exe -ErrorAction SilentlyContinue) {
    $ISCC = "ISCC.exe"
} elseif (Test-Path "C:\Program Files (x86)\Inno Setup 6\ISCC.exe") {
    $ISCC = "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
} elseif (Test-Path "C:\Program Files\Inno Setup 6\ISCC.exe") {
    $ISCC = "C:\Program Files\Inno Setup 6\ISCC.exe"
}

if (-not $ISCC) {
    Write-Error "Inno Setup 6 not found. Download from https://jrsoftware.org/download.php/is.exe"
    exit 1
}

& $ISCC installer.iss

if ($LASTEXITCODE -eq 0) {
    Write-Host "Setup build SUCCESS!" -ForegroundColor Green
    Write-Host "Location: MODIT_EnglishBoard_RELEASE\Installer\MODIT_EnglishBoard_Setup_v1.0.0.exe"
}
