from pathlib import Path
from tempfile import TemporaryDirectory


def smoke_test() -> None:
    import cv2
    import numpy as np
    from PySide6.QtGui import QIcon
    from PySide6.QtWidgets import QApplication

    from core.app_info import APP_NAME, APP_VERSION
    from core.pose import Joint, PoseFrame, estimate_poses
    from core.prediction import predict_motion
    from core.video import VideoSource
    from storage.video import write_skeleton_video
    from uhmp_entry import APP_ICON
    from ui.main_window import MainWindow

    app = QApplication([])
    window = MainWindow()
    assert APP_NAME == "Universal Human Motion Precision" and APP_VERSION == "1.4.1"
    assert not QIcon(str(APP_ICON)).isNull()
    assert not window.grab().isNull()

    with TemporaryDirectory() as folder:
        video = Path(folder) / "fixture.mp4"
        writer = cv2.VideoWriter(str(video), cv2.VideoWriter_fourcc(*"mp4v"), 30, (64, 64))
        assert writer.isOpened()
        for _ in range(6):
            writer.write(np.zeros((64, 64, 3), dtype=np.uint8))
        writer.release()
        source = VideoSource(video, 30, 6, 64, 64)
        assert len(tuple(estimate_poses(source))) == 6

        joints = tuple(Joint((0.18 if i % 2 else -0.18, i * 0.025, 0.0), 1.0, 1.0)
                       for i in range(33))
        observed = tuple(PoseFrame(round(i * 1000 / 30), joints, action_state="Standing",
                                   action_origin="rule") for i in range(60))
        result = predict_motion(observed, future_frames=12)
        assert len(result.frames) == 12 and result.evidence_frames == 12
        write_skeleton_video(Path(folder) / "output.mp4", result.frames)
    window.close()
    app.quit()
