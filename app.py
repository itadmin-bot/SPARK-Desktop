import sys

from PySide6.QtWidgets import (
    QApplication
)

from PySide6.QtGui import (
    QIcon
)

from PySide6.QtCore import (
    QTimer
)

from ui.splash_screen import (
    SplashScreen
)

from ui.main_window import (
    MainWindow
)

from config import (
    APP_NAME,
    APP_VERSION
)


def main():

    app = QApplication(
        sys.argv
    )

    app.setApplicationName(
        APP_NAME
    )

    app.setApplicationVersion(
        APP_VERSION
    )

    app.setOrganizationName(
        "TIDE' HOTELS AND RESORTS LTD."
    )

    app.setWindowIcon(
        QIcon(
            "assets/tide.ico"
        )
    )

    splash = SplashScreen()

    splash.show()

    def start_application():

        splash.set_status(
            "Opening Revenue Terminal..."
        )

        window = MainWindow()

        window.show()

        splash.close()

        app.main_window = window

    QTimer.singleShot(
        2000,
        start_application
    )

    sys.exit(
        app.exec()
    )


if __name__ == "__main__":
    main()