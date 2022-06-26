# -*- mode: python ; coding: utf-8 -*-


block_cipher = None


a = Analysis(
    ['pyjamas/pjscore.py'],
    pathex=[],
    binaries=[],
    datas=[('pyjamas/pyjamas.tif', '.')],
    hiddenimports=['pyjamas.rplugins.base', 'skimage.filters.thresholding', 'skimage.filters.edges', 'sklearn.utils._typedefs'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)
pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='pyjamas',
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
    icon='pyjamas/pyjamas.ico',
)
coll = COLLECT(
    exe,
    a.binaries,
    a.zipfiles,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='pyjamas',
)
app = BUNDLE(
    coll,
    name='pyjamas.app',
    icon='pyjamas/pyjamas.ico',
    bundle_identifier=None,
    version='2022.6.1',
)
