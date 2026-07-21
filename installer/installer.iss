; MODIT EnglishBoard - Inno Setup Script
; Professional Windows Installer for High Schools
; Requires Inno Setup 6.x from https://jrsoftware.org/isinfo.php
; Compile with: ISCC.exe installer.iss -> Creates Setup EXE in Output/

#define MyAppName "MODIT EnglishBoard"
#define MyAppVersion "1.0.0"
#define MyAppPublisher "MODIT Technologies"
#define MyAppURL "https://www.modit.ug"
#define MyAppExeName "MODIT EnglishBoard.exe"

[Setup]
AppId={{MODIT-ENGLISHBOARD-2026-UG}}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppPublisher={#MyAppPublisher}
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}
AppUpdatesURL={#MyAppURL}
DefaultDirName={pf}\MODIT Technologies\{#MyAppName}
DefaultGroupName=MODIT Technologies
AllowNoIcons=yes
LicenseFile=..\LICENSE.txt
OutputDir=..\MODIT_EnglishBoard_RELEASE\Installer
OutputBaseFilename=MODIT_EnglishBoard_Setup_v1.0.0
Compression=lzma2/ultra64
SolidCompression=yes
WizardStyle=modern
WizardSizePercent=120,120
SetupIconFile=..\assets\icons\app.ico
UninstallDisplayIcon={app}\{#MyAppExeName}
ArchitecturesInstallIn64BitMode=x64
DisableProgramGroupPage=yes
InfoBeforeFile=..\BUILD_INSTRUCTIONS.md
InfoAfterFile=..\FINAL_DELIVERY.md
; Offline installer - no internet needed
DisableDirPage=no
MinVersion=10.0
; Visual style
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked
Name: "quicklaunchicon"; Description: "{cm:CreateQuickLaunchIcon}"; GroupDescription: "{cm:AdditionalIcons}"; Flags: unchecked; OnlyBelowVersion: 6.1

[Files]
; Main executable and dependencies - built by PyInstaller on Windows
; On Windows after build: dist\MODIT EnglishBoard\* -> {app}
Source: "..\dist\MODIT EnglishBoard\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs
; For Linux demo build fallback (will be replaced by Windows build on Windows PC):
Source: "..\..\_temp_placeholder\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs skipifsourcedoesntexist
; Assets and templates (if not in _internal)
Source: "..\assets\*"; DestDir: "{app}\assets"; Flags: ignoreversion recursesubdirs
Source: "..\templates\*"; DestDir: "{app}\templates"; Flags: ignoreversion recursesubdirs skipifsourcedoesntexist
Source: "..\README.md"; DestDir: "{app}"; Flags: ignoreversion
Source: "..\FINAL_DELIVERY.md"; DestDir: "{app}"; Flags: ignoreversion

[Icons]
Name: "{group}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; IconFilename: "{app}\assets\icons\app.ico"
Name: "{group}\MODIT Technologies"; Filename: "{#MyAppURL}"
Name: "{group}\{cm:UninstallProgram,{#MyAppName}}"; Filename: "{uninstallexe}"
Name: "{autodesktop}\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: desktopicon; IconFilename: "{app}\assets\icons\app.ico"
Name: "{userappdata}\Microsoft\Internet Explorer\Quick Launch\{#MyAppName}"; Filename: "{app}\{#MyAppExeName}"; Tasks: quicklaunchicon

[Run]
Filename: "{app}\{#MyAppExeName}"; Description: "{cm:LaunchProgram,{#StringChange(MyAppName, '&', '&&')}}"; Flags: nowait postinstall skipifsilent

[UninstallDelete]
Type: filesandordirs; Name: "{app}\data"
Type: files; Name: "{app}\*.log"

[Code]
function InitializeSetup(): Boolean;
begin
  MsgBox('Welcome to MODIT EnglishBoard Setup!' + #13#13 +
         'The Digital English Classroom for High Schools' + #13 +
         'by MODIT Technologies' + #13#13 +
         'This installer will install the offline application.' + #13 +
         'No internet is required after installation.' + #13#13 +
         'Version: 1.0.0', mbInformation, MB_OK);
  Result := True;
end;

procedure CurStepChanged(CurStep: TSetupStep);
begin
  if CurStep = ssPostInstall then
  begin
    // Create data directory for offline DB
    CreateDir(ExpandConstant('{app}\data'));
    CreateDir(ExpandConstant('{app}\data\resources'));
  end;
end;
