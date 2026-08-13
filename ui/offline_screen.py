from PySide6.QtCore import (
    Signal,
    Qt
)

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QPushButton
)

from config import (
    APP_NAME,
    APP_VERSION
)


class OfflineScreen(QWidget):

    retry_requested = Signal()

    def __init__(self):

        super().__init__()

        self.setup_ui()

    def setup_ui(self):

        layout = QVBoxLayout()

        layout.setAlignment(
            Qt.AlignCenter
        )

        title = QLabel(
            "No Internet Connection"
        )

        title.setAlignment(
            Qt.AlignCenter
        )

        title.setStyleSheet(
            """
            font-size: 30px;
            font-weight: bold;
            """
        )

        message = QLabel(
            "Please check your internet connection "
            "and try again."
        )

        message.setAlignment(
            Qt.AlignCenter
        )

        message.setWordWrap(
            True
        )

        retry = QPushButton(
            "TRY AGAIN"
        )

        retry.setMinimumSize(
            180,
            50
        )

        retry.clicked.connect(
            self.retry_requested.emit
        )

        version = QLabel(
            f"{APP_NAME} • v{APP_VERSION}"
        )

        version.setAlignment(
            Qt.AlignCenter
        )

        layout.addWidget(title)
        layout.addSpacing(15)
        layout.addWidget(message)
        layout.addSpacing(25)
        layout.addWidget(retry)
        layout.addSpacing(30)
        layout.addWidget(version)

        self.setLayout(
            layout
        )