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


class ErrorScreen(QWidget):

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
            "Revenue Terminal Unavailable"
        )

        title.setAlignment(
            Qt.AlignCenter
        )

        title.setStyleSheet(
            """
            font-size: 28px;
            font-weight: bold;
            """
        )

        message = QLabel(
            "We could not connect to the "
            "Tidé Revenue Terminal server."
        )

        message.setAlignment(
            Qt.AlignCenter
        )

        retry = QPushButton(
            "RETRY"
        )

        retry.setMinimumSize(
            180,
            50
        )

        retry.clicked.connect(
            self.retry_requested.emit
        )

        layout.addWidget(title)
        layout.addSpacing(15)
        layout.addWidget(message)
        layout.addSpacing(25)
        layout.addWidget(retry)

        self.setLayout(
            layout
        )