from PySide6.QtCore import (
    Qt,
    QTimer
)

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QProgressBar
)

from PySide6.QtGui import QPixmap

from config import (
    APP_NAME,
    APP_VERSION
)


class SplashScreen(QWidget):

    def __init__(self):

        super().__init__()

        self.setWindowFlags(
            Qt.FramelessWindowHint |
            Qt.WindowStaysOnTopHint
        )

        self.setFixedSize(
            600,
            400
        )

        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout()

        layout.setAlignment(
            Qt.AlignCenter
        )

        logo = QLabel()

        pixmap = QPixmap(
            "assets/logo.png"
        )

        if not pixmap.isNull():

            pixmap = pixmap.scaled(
                250,
                150,
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation
            )

            logo.setPixmap(
                pixmap
            )

        logo.setAlignment(
            Qt.AlignCenter
        )

        title = QLabel(
            APP_NAME
        )

        title.setAlignment(
            Qt.AlignCenter
        )

        title.setStyleSheet(
            """
            font-size: 26px;
            font-weight: bold;
            """
        )

        version = QLabel(
            f"Version {APP_VERSION}"
        )

        version.setAlignment(
            Qt.AlignCenter
        )

        self.status = QLabel(
            "Starting Revenue Terminal..."
        )

        self.status.setAlignment(
            Qt.AlignCenter
        )

        self.progress = QProgressBar()

        self.progress.setRange(
            0,
            0
        )

        layout.addWidget(logo)
        layout.addWidget(title)
        layout.addWidget(version)

        layout.addSpacing(20)

        layout.addWidget(
            self.status
        )

        layout.addWidget(
            self.progress
        )

        self.setLayout(
            layout
        )

    def set_status(self, message):

        self.status.setText(
            message
        )