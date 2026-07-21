# Packaging for Windows Offline Deployment

## Folder Structure for Schools
```
MODIT EnglishBoard/
  app.py
  core/
  modules/
  ui/
  assets/icons/app.ico
  requirements.txt
  data/ (auto-created)
  build_windows.bat
```

## Distribution Options

### Option A: Portable ZIP (Recommended for schools with no installer rights)
1. Build exe -> dist folder
2. ZIP `dist/MODIT EnglishBoard` folder
3. Name: `MODIT_EnglishBoard_v1.0_Portable.zip`
4. Teachers unzip and double-click .exe - No install needed!

### Option B: Installer EXE
Use Inno Setup 6 to pack into single setup.exe.

### Option C: Source + Run.bat
For IT labs with Python:
Just give them source + run.bat

## Offline Guarantee
- No internet check
- SQLite file stays in `data/englishboard.db`
- All resources in `data/resources/`
- Works behind school firewall

## Version Info (for exe properties)
- FileVersion: 1.0.0.0
- ProductName: MODIT EnglishBoard
- Company: MODIT Technologies
- Description: The Digital English Classroom for High Schools

Add to spec file:
```
version='1.0.0',
company='MODIT Technologies'
```

