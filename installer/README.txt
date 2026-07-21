MODIT EnglishBoard - Installer Builder
======================================

WHAT IS THIS?
-------------
This folder contains Inno Setup script to create a professional Windows
installer (Setup.exe) that schools can double-click to install.

FILES:
------
- installer.iss                  - Inno Setup script (main config)
- build_installer.bat            - Double-click to build Setup.exe
- build_installer.ps1            - PowerShell builder
- README.txt                     - This file

REQUIREMENTS TO BUILD SETUP.EXE (on Windows):
--------------------------------------------
1. First build the app exe: Run build_windows.bat in root (creates dist\)
2. Install Inno Setup 6: https://jrsoftware.org/download.php/is.exe (Free, 5MB)
3. Double-click build_installer.bat in this installer/ folder
4. Wait 1 minute -> Creates MODIT_EnglishBoard_RELEASE/Installer/MODIT_EnglishBoard_Setup_v1.0.0.exe

OUTPUT:
-------
- Installer file: MODIT_EnglishBoard_RELEASE/Installer/MODIT_EnglishBoard_Setup_v1.0.0.exe
- Size: ~200-300MB (includes all Qt6 DLLs, offline DB)
- Type: Single file installer for easy USB distribution

FEATURES OF INSTALLER:
----------------------
- Modern wizard UI
- License agreement page
- Choose install folder (default: Program Files\MODIT Technologies\MODIT EnglishBoard)
- Create Desktop icon (optional)
- Create Start Menu shortcuts
- Auto-creates data/ folder for offline database
- Launch app after install checkbox
- Uninstaller included (Add/Remove Programs)

FOR SCHOOLS - HOW TO INSTALL:
-----------------------------
1. Give them: MODIT_EnglishBoard_Setup_v1.0.0.exe (single file)
2. Teacher double-clicks -> Next -> Next -> Install -> Finish
3. App launches, works offline forever
4. No Python needed, no internet needed

ALTERNATIVE - PORTABLE ZIP (No installer needed):
------------------------------------------------
If schools cannot install (no admin rights), give them:
  dist/MODIT EnglishBoard/ folder ZIPPED as MODIT_EnglishBoard_Portable.zip
Teacher unzips and double-clicks MODIT EnglishBoard.exe inside.

SUPPORT: support@modit.ug
