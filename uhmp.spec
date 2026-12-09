# -*- mode: python ; coding: utf-8 -*-
from pathlib import Path
import sys

from PyInstaller.utils.hooks import collect_all, copy_metadata

project = Path(SPECPATH)
media_data, media_binaries, media_imports = collect_all("mediapipe")
metadata = copy_metadata("mediapipe", recursive=True)

a = Analysis(
    ["launcher.py"],
    pathex=[str(project)],
    binaries=media_binaries,
    datas=[(str(project / "payload"), "payload"), *media_data, *metadata],
    hiddenimports=media_imports + ["PySide6.QtMultimedia", "cv2", "numpy", "numpy.typing"],
    excludes=["IPython", "pytest", "tkinter", "scipy", "pandas"],
    noarchive=False,
)
pyz = PYZ(a.pure)
exe = EXE(
    pyz, a.scripts, [],
    exclude_binaries=True,
    name="UHMP",
    console=False,
    icon=str(project / "payload/assets/action-vision.ico") if sys.platform == "win32" else
         str(project / "payload/assets/action-vision.png") if sys.platform == "darwin" else None,
    upx=False,
)
coll = COLLECT(exe, a.binaries, a.datas, upx=False, name="UHMP")
if sys.platform == "darwin":
    app = BUNDLE(
        coll,
        name="UHMP.app",
        icon=str(project / "payload/assets/action-vision.png"),
        bundle_identifier="com.kangminjun2024.UHMP",
        info_plist={
            "CFBundleDisplayName": "Universal Human Motion Precision",
            "CFBundleShortVersionString": "1.4.1",
            "NSCameraUsageDescription": "UHMP records short videos for local pose analysis.",
        },
    )
