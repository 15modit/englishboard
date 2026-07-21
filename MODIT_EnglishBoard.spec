# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path
ROOT = Path('.').resolve()

a = Analysis(
    ['app.py'],
    pathex=[str(ROOT)],
    binaries=[],
    datas=[
        ('assets', 'assets'),
        ('templates', 'templates'),
        ('data', 'data'),
    ],
    hiddenimports=['sqlalchemy', 'sqlalchemy.sql.default_comparator', 'reportlab', 'docx', 'PIL', 'PySide6.QtMultimedia'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='MODIT EnglishBoard',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['assets/icons/app.ico'] if (ROOT / 'assets/icons/app.ico').exists() else [],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='MODIT EnglishBoard',
)
