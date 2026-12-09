# Third-party components

The application bundles unmodified third-party libraries as separate runtime components. The project license covers only UHMP-owned material. Third-party license notices, including rights to modify or reverse engineer a component for debugging such modifications, continue to apply to those components.

- Qt / PySide6 / Shiboken 6.12.1 use their applicable Qt and Qt for Python licenses. The shared libraries are separate in the application bundle. See the [Qt 6.12.1 source archive](https://download.qt.io/official_releases/qt/6.12/6.12.1/single/) and the [Qt for Python v6.12.1 source tree](https://code.qt.io/cgit/pyside/pyside-setup.git/tag/?h=v6.12.1).
- MediaPipe and the [Pose Landmarker Lite model](https://huggingface.co/litert-community/MediaPipe-PoseLandmarker-Lite) are distributed under Apache License 2.0.
- OpenCV and codec components use their respective licenses and notices. The [OpenCV wheel project](https://github.com/opencv/opencv-python) provides the packaging source and FFmpeg references for those wheels.
- NumPy, Python, PyInstaller, and other included components are covered by their respective licenses. License texts shipped with the installed distributions are collected under `third-party-notices/` inside each release archive.
