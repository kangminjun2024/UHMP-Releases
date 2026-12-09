import os
from pathlib import Path
import sys


def main() -> int:
    root = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent))
    sys.path.insert(0, str(root / "payload"))
    os.environ.setdefault("MPLBACKEND", "Agg")
    import cv2

    if sys.platform.startswith("linux"):
        for key in ("QT_QPA_PLATFORM_PLUGIN_PATH", "QT_QPA_FONTDIR"):
            if "cv2" in os.environ.get(key, ""):
                os.environ.pop(key)
    if "--smoke-test" in sys.argv:
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        from smoke_test import smoke_test

        smoke_test()
        return 0

    from uhmp_entry import main as run_application

    return run_application()


if __name__ == "__main__":
    raise SystemExit(main())
