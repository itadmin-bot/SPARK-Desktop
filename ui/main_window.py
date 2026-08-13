import os
from datetime import datetime

from PySide6.QtCore import (
    QUrl,
    QTimer,
    Qt,
    QSize,
    QPoint,
)

from PySide6.QtGui import (
    QIcon,
    QPixmap,
)

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QStackedWidget,
    QLabel,
    QPushButton,
    QToolButton,
    QSizePolicy,
    QFrame,
    QProgressBar,
)

from PySide6.QtWebEngineWidgets import QWebEngineView

from PySide6.QtWebEngineCore import (
    QWebEngineProfile,
    QWebEnginePage,
    QWebEngineSettings,
)

from config import (
    APP_NAME,
    APP_VERSION,
    APP_URL,
    APP_DOMAIN,
)

from ui.offline_screen import OfflineScreen
from ui.error_screen import ErrorScreen


# =========================================================
# TIDÉ HOTELS & RESORTS
# REVENUE TERMINAL
#
# WINDOWS DESKTOP APPLICATION
#
# The actual Revenue Terminal remains hosted on Vercel.
#
# Python provides the desktop application shell only.
# =========================================================


class CustomTitleBar(QFrame):

    """
    Professional custom Windows title bar.

    This replaces the normal Windows title bar so that
    the application does not display:

        Tidé Hotels & Resorts Revenue Terminal

    at the very top.

    Instead, we control the entire title bar ourselves.
    """

    def __init__(
        self,
        parent=None
    ):

        super().__init__(
            parent
        )

        self.parent_window = parent

        self.drag_position = QPoint()

        self.dragging = False

        self.setObjectName(
            "CustomTitleBar"
        )

        self.setFixedHeight(
            46
        )

        self.setup_ui()

    # =====================================================
    # UI
    # =====================================================

    def setup_ui(self):

        layout = QHBoxLayout(
            self
        )

        layout.setContentsMargins(
            14,
            0,
            4,
            0
        )

        layout.setSpacing(
            10
        )

        # =================================================
        # TIDÉ ICON
        # =================================================

        self.icon_label = QLabel()

        self.icon_label.setFixedSize(
            27,
            27
        )

        icon_path = self.parent_window.resource_path(
            "assets/tide.ico"
        )

        if os.path.exists(icon_path):

            icon = QIcon(
                icon_path
            )

            pixmap = icon.pixmap(
                QSize(
                    27,
                    27
                )
            )

            self.icon_label.setPixmap(
                pixmap
            )

        self.icon_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            self.icon_label
        )

        # =================================================
        # APPLICATION NAME
        # =================================================

        title = QLabel(
            "TIDÉ HOTELS & RESORTS"
        )

        title.setObjectName(
            "WindowBrand"
        )

        layout.addWidget(
            title
        )

        # =================================================
        # SEPARATOR
        # =================================================

        separator = QLabel(
            "•"
        )

        separator.setObjectName(
            "WindowSeparator"
        )

        layout.addWidget(
            separator
        )

        # =================================================
        # APPLICATION MODULE
        # =================================================

        module = QLabel(
            "REVENUE TERMINAL"
        )

        module.setObjectName(
            "WindowModule"
        )

        layout.addWidget(
            module
        )

        # =================================================
        # SPACER
        # =================================================

        spacer = QWidget()

        spacer.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred
        )

        layout.addWidget(
            spacer
        )

        # =================================================
        # VERSION
        # =================================================

        version = QLabel(
            APP_VERSION
        )

        version.setObjectName(
            "WindowVersion"
        )

        layout.addWidget(
            version
        )

        # =================================================
        # MINIMIZE
        # =================================================

        self.minimize_button = (
            self.create_window_button(
                "−",
                "Minimize"
            )
        )

        self.minimize_button.clicked.connect(
            self.minimize_window
        )

        layout.addWidget(
            self.minimize_button
        )

        # =================================================
        # MAXIMIZE
        # =================================================

        self.maximize_button = (
            self.create_window_button(
                "□",
                "Maximize"
            )
        )

        self.maximize_button.clicked.connect(
            self.maximize_window
        )

        layout.addWidget(
            self.maximize_button
        )

        # =================================================
        # CLOSE
        # =================================================

        self.close_button = (
            self.create_window_button(
                "×",
                "Close"
            )
        )

        self.close_button.setObjectName(
            "CloseWindowButton"
        )

        self.close_button.clicked.connect(
            self.close_window
        )

        layout.addWidget(
            self.close_button
        )

    # =====================================================
    # WINDOW BUTTON
    # =====================================================

    def create_window_button(
        self,
        text,
        tooltip
    ):

        button = QPushButton(
            text
        )

        button.setObjectName(
            "WindowButton"
        )

        button.setToolTip(
            tooltip
        )

        button.setFixedSize(
            42,
            36
        )

        button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        return button

    # =====================================================
    # MINIMIZE
    # =====================================================

    def minimize_window(self):

        self.parent_window.showMinimized()

    # =====================================================
    # MAXIMIZE
    # =====================================================

    def maximize_window(self):

        self.parent_window.toggle_maximize()

    # =====================================================
    # CLOSE
    # =====================================================

    def close_window(self):

        self.parent_window.close()

    # =====================================================
    # MOUSE PRESS
    # =====================================================

    def mousePressEvent(
        self,
        event
    ):

        if (
            event.button()
            == Qt.MouseButton.LeftButton
        ):

            self.drag_position = (
                event.globalPosition().toPoint()
                - self.parent_window.frameGeometry().topLeft()
            )

            self.dragging = True

            event.accept()

            return

        super().mousePressEvent(
            event
        )

    # =====================================================
    # MOUSE MOVE
    # =====================================================

    def mouseMoveEvent(
        self,
        event
    ):

        if (
            self.dragging
            and
            event.buttons()
            & Qt.MouseButton.LeftButton
        ):

            if (
                not self.parent_window.isMaximized()
                and
                not self.parent_window.fullscreen
            ):

                self.parent_window.move(
                    event.globalPosition().toPoint()
                    - self.drag_position
                )

            event.accept()

            return

        super().mouseMoveEvent(
            event
        )

    # =====================================================
    # MOUSE RELEASE
    # =====================================================

    def mouseReleaseEvent(
        self,
        event
    ):

        self.dragging = False

        super().mouseReleaseEvent(
            event
        )

    # =====================================================
    # DOUBLE CLICK
    # =====================================================

    def mouseDoubleClickEvent(
        self,
        event
    ):

        if (
            event.button()
            == Qt.MouseButton.LeftButton
        ):

            self.parent_window.toggle_maximize()

            event.accept()

            return

        super().mouseDoubleClickEvent(
            event
        )


# =========================================================
# MAIN WINDOW
# =========================================================


class MainWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        # =================================================
        # STATE
        # =================================================

        self.fullscreen = False

        self.closing = False

        self.browser_loading = False

        self.page_loaded_once = False

        self.manual_refresh = False

        # =================================================
        # REMOVE WINDOWS TITLE BAR
        # =================================================

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            |
            Qt.WindowType.Window
        )

        # =================================================
        # WINDOW SIZE
        # =================================================

        self.setMinimumSize(
            1100,
            700
        )

        self.resize(
            1440,
            900
        )

        # =================================================
        # WINDOW TITLE
        #
        # Keep this internally available, but because the
        # window is frameless it will NOT appear as a
        # Windows title bar.
        # =================================================

        self.setWindowTitle(
            APP_NAME
        )

        # =================================================
        # ICON
        # =================================================

        icon_path = self.resource_path(
            "assets/tide.ico"
        )

        if os.path.exists(icon_path):

            self.setWindowIcon(
                QIcon(
                    icon_path
                )
            )

        # =================================================
        # BROWSER
        # =================================================

        self.setup_browser()

        # =================================================
        # UI
        # =================================================

        self.setup_ui()

        # =================================================
        # STYLES
        # =================================================

        self.setup_styles()

        # =================================================
        # TIMERS
        # =================================================

        self.setup_timers()

        # =================================================
        # LOAD
        # =================================================

        QTimer.singleShot(
            150,
            self.load_application
        )

    # =====================================================
    # RESOURCE PATH
    # =====================================================

    def resource_path(
        self,
        relative_path
    ):

        base_path = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        return os.path.join(
            base_path,
            relative_path
        )

    # =====================================================
    # BROWSER
    # =====================================================

    def setup_browser(self):

        # -------------------------------------------------
        # Persistent browser profile
        # -------------------------------------------------

        profile_path = os.path.join(
            os.path.expanduser("~"),
            "AppData",
            "Local",
            "TideHotels",
            "RevenueTerminal",
            "BrowserProfile"
        )

        os.makedirs(
            profile_path,
            exist_ok=True
        )

        # -------------------------------------------------
        # WebEngine Profile
        #
        # IMPORTANT:
        #
        # We DO NOT manually delete this profile on close.
        # Qt will manage its lifetime safely.
        # -------------------------------------------------

        self.profile = QWebEngineProfile(
            "TideRevenueProfile",
            self
        )

        self.profile.setPersistentStoragePath(
            profile_path
        )

        self.profile.setPersistentCookiesPolicy(
            QWebEngineProfile.PersistentCookiesPolicy.ForcePersistentCookies
        )

        # -------------------------------------------------
        # Cache
        # -------------------------------------------------

        try:

            self.profile.setHttpCacheType(
                QWebEngineProfile.HttpCacheType.DiskHttpCache
            )

            self.profile.setHttpCacheMaximumSize(
                150 * 1024 * 1024
            )

        except Exception:

            pass

        # -------------------------------------------------
        # Browser
        # -------------------------------------------------

        self.browser = QWebEngineView()

        self.browser.setObjectName(
            "RevenueBrowser"
        )

        # -------------------------------------------------
        # Page
        # -------------------------------------------------

        self.page = QWebEnginePage(
            self.profile,
            self.browser
        )

        self.browser.setPage(
            self.page
        )

        # -------------------------------------------------
        # Browser settings
        # -------------------------------------------------

        settings = self.browser.settings()

        settings.setAttribute(
            QWebEngineSettings.WebAttribute.JavascriptEnabled,
            True
        )

        settings.setAttribute(
            QWebEngineSettings.WebAttribute.LocalStorageEnabled,
            True
        )

        settings.setAttribute(
            QWebEngineSettings.WebAttribute.ErrorPageEnabled,
            True
        )

        settings.setAttribute(
            QWebEngineSettings.WebAttribute.FullScreenSupportEnabled,
            True
        )

        settings.setAttribute(
            QWebEngineSettings.WebAttribute.JavascriptCanOpenWindows,
            True
        )

        settings.setAttribute(
            QWebEngineSettings.WebAttribute.JavascriptCanAccessClipboard,
            True
        )

        # -------------------------------------------------
        # No browser context menu
        # -------------------------------------------------

        self.browser.setContextMenuPolicy(
            Qt.ContextMenuPolicy.NoContextMenu
        )

        # -------------------------------------------------
        # Browser signals
        # -------------------------------------------------

        self.browser.loadStarted.connect(
            self.browser_load_started
        )

        self.browser.loadProgress.connect(
            self.browser_load_progress
        )

        self.browser.loadFinished.connect(
            self.browser_load_finished
        )

        self.browser.urlChanged.connect(
            self.handle_url_change
        )

        # -------------------------------------------------
        # Renderer crash recovery
        # -------------------------------------------------

        try:

            self.page.renderProcessTerminated.connect(
                self.render_process_terminated
            )

        except Exception:

            pass

    # =====================================================
    # MAIN UI
    # =====================================================

    def setup_ui(self):

        # =================================================
        # CENTRAL
        # =================================================

        self.central = QWidget()

        self.central.setObjectName(
            "CentralWidget"
        )

        main_layout = QVBoxLayout(
            self.central
        )

        main_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        main_layout.setSpacing(
            0
        )

        # =================================================
        # CUSTOM TITLE BAR
        # =================================================

        self.title_bar = (
            CustomTitleBar(
                self
            )
        )

        main_layout.addWidget(
            self.title_bar
        )

        # =================================================
        # MAIN HEADER
        # =================================================

        self.header = (
            self.create_header()
        )

        main_layout.addWidget(
            self.header
        )

        # =================================================
        # NAVIGATION
        # =================================================

        self.navigation = (
            self.create_navigation()
        )

        main_layout.addWidget(
            self.navigation
        )

        # =================================================
        # STACK
        # =================================================

        self.stack = QStackedWidget()

        # -------------------------------------------------
        # Browser
        # -------------------------------------------------

        self.stack.addWidget(
            self.browser
        )

        # -------------------------------------------------
        # Offline
        # -------------------------------------------------

        self.offline_screen = (
            OfflineScreen()
        )

        self.stack.addWidget(
            self.offline_screen
        )

        # -------------------------------------------------
        # Error
        # -------------------------------------------------

        self.error_screen = (
            ErrorScreen()
        )

        self.stack.addWidget(
            self.error_screen
        )

        main_layout.addWidget(
            self.stack
        )

        # =================================================
        # CENTRAL WIDGET
        # =================================================

        self.setCentralWidget(
            self.central
        )

        # =================================================
        # RETRY BUTTONS
        # =================================================

        try:

            self.offline_screen.retry_requested.connect(
                self.retry_loading
            )

        except Exception:

            pass

        try:

            self.error_screen.retry_requested.connect(
                self.retry_loading
            )

        except Exception:

            pass

        # =================================================
        # LOADING OVERLAY
        # =================================================

        self.create_loading_overlay()

        # =================================================
        # FULLSCREEN BUTTON
        # =================================================

        self.create_fullscreen_exit_button()

    # =====================================================
    # HEADER
    # =====================================================

    def create_header(self):

        header = QFrame()

        header.setObjectName(
            "Header"
        )

        header.setFixedHeight(
            88
        )

        layout = QHBoxLayout(
            header
        )

        layout.setContentsMargins(
            28,
            8,
            28,
            8
        )

        layout.setSpacing(
            18
        )

        # =================================================
        # LOGO
        # =================================================

        logo = QLabel()

        logo_path = self.resource_path(
            "assets/logo.png"
        )

        if os.path.exists(
            logo_path
        ):

            pixmap = QPixmap(
                logo_path
            )

            pixmap = pixmap.scaled(
                145,
                62,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            logo.setPixmap(
                pixmap
            )

        else:

            logo.setText(
                "THR"
            )

        logo.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        logo.setMinimumWidth(
            145
        )

        layout.addWidget(
            logo
        )

        # =================================================
        # DIVIDER
        # =================================================

        divider = QFrame()

        divider.setFrameShape(
            QFrame.Shape.VLine
        )

        divider.setObjectName(
            "HeaderDivider"
        )

        layout.addWidget(
            divider
        )

        # =================================================
        # TITLE
        # =================================================

        title_container = QWidget()

        title_layout = QVBoxLayout(
            title_container
        )

        title_layout.setContentsMargins(
            0,
            0,
            0,
            0
        )

        title_layout.setSpacing(
            1
        )

        title = QLabel(
            "REVENUE TERMINAL"
        )

        title.setObjectName(
            "HeaderTitle"
        )

        subtitle = QLabel(
            "Tidé Hotels & Resorts"
        )

        subtitle.setObjectName(
            "HeaderSubtitle"
        )

        title_layout.addWidget(
            title
        )

        title_layout.addWidget(
            subtitle
        )

        layout.addWidget(
            title_container
        )

        # =================================================
        # SPACER
        # =================================================

        spacer = QWidget()

        spacer.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred
        )

        layout.addWidget(
            spacer
        )

        # =================================================
        # CONNECTION BADGE
        # =================================================

        self.connection_badge = QFrame()

        self.connection_badge.setObjectName(
            "ConnectionBadge"
        )

        connection_layout = QHBoxLayout(
            self.connection_badge
        )

        connection_layout.setContentsMargins(
            13,
            7,
            13,
            7
        )

        connection_layout.setSpacing(
            7
        )

        self.connection_dot = QLabel(
            "●"
        )

        self.connection_dot.setObjectName(
            "ConnectionDot"
        )

        self.connection_text = QLabel(
            "Starting..."
        )

        self.connection_text.setObjectName(
            "ConnectionText"
        )

        connection_layout.addWidget(
            self.connection_dot
        )

        connection_layout.addWidget(
            self.connection_text
        )

        layout.addWidget(
            self.connection_badge
        )

        # =================================================
        # VERSION
        # =================================================

        version_frame = QFrame()

        version_frame.setObjectName(
            "VersionBadge"
        )

        version_layout = QVBoxLayout(
            version_frame
        )

        version_layout.setContentsMargins(
            12,
            5,
            12,
            5
        )

        version_layout.setSpacing(
            0
        )

        version_label = QLabel(
            "VERSION"
        )

        version_label.setObjectName(
            "VersionLabel"
        )

        version_value = QLabel(
            APP_VERSION
        )

        version_value.setObjectName(
            "VersionValue"
        )

        version_layout.addWidget(
            version_label
        )

        version_layout.addWidget(
            version_value
        )

        layout.addWidget(
            version_frame
        )

        # =================================================
        # CLOCK
        # =================================================

        self.clock = QLabel()

        self.clock.setObjectName(
            "Clock"
        )

        self.clock.setMinimumWidth(
            155
        )

        layout.addWidget(
            self.clock
        )

        # =================================================
        # FULLSCREEN
        # =================================================

        fullscreen_button = QPushButton(
            "⛶"
        )

        fullscreen_button.setObjectName(
            "HeaderButton"
        )

        fullscreen_button.setToolTip(
            "Fullscreen (F11)"
        )

        fullscreen_button.setFixedSize(
            42,
            42
        )

        fullscreen_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        fullscreen_button.clicked.connect(
            self.toggle_fullscreen
        )

        layout.addWidget(
            fullscreen_button
        )

        return header

    # =====================================================
    # NAVIGATION
    # =====================================================

    def create_navigation(self):

        navigation = QFrame()

        navigation.setObjectName(
            "Navigation"
        )

        navigation.setFixedHeight(
            52
        )

        layout = QHBoxLayout(
            navigation
        )

        layout.setContentsMargins(
            20,
            0,
            20,
            0
        )

        layout.setSpacing(
            5
        )

        # =================================================
        # BACK
        # =================================================

        back = self.create_nav_button(
            "←",
            "Back"
        )

        back.clicked.connect(
            self.go_back
        )

        layout.addWidget(
            back
        )

        # =================================================
        # FORWARD
        # =================================================

        forward = self.create_nav_button(
            "→",
            "Forward"
        )

        forward.clicked.connect(
            self.go_forward
        )

        layout.addWidget(
            forward
        )

        # =================================================
        # REFRESH
        # =================================================

        self.refresh_button = (
            self.create_nav_button(
                "⟳",
                "Refresh Revenue Terminal"
            )
        )

        self.refresh_button.clicked.connect(
            self.refresh_application
        )

        layout.addWidget(
            self.refresh_button
        )

        # =================================================
        # SEPARATOR
        # =================================================

        separator = QFrame()

        separator.setFrameShape(
            QFrame.Shape.VLine
        )

        separator.setObjectName(
            "NavSeparator"
        )

        layout.addWidget(
            separator
        )

        # =================================================
        # CURRENT PAGE
        # =================================================

        current = QLabel(
            "Revenue Terminal"
        )

        current.setObjectName(
            "CurrentPage"
        )

        layout.addWidget(
            current
        )

        # =================================================
        # SPACER
        # =================================================

        spacer = QWidget()

        spacer.setSizePolicy(
            QSizePolicy.Policy.Expanding,
            QSizePolicy.Policy.Preferred
        )

        layout.addWidget(
            spacer
        )

        # =================================================
        # STATUS
        # =================================================

        self.navigation_status = QLabel(
            "Starting..."
        )

        self.navigation_status.setObjectName(
            "NavigationStatus"
        )

        layout.addWidget(
            self.navigation_status
        )

        return navigation

    # =====================================================
    # NAVIGATION BUTTON
    # =====================================================

    def create_nav_button(
        self,
        icon,
        tooltip
    ):

        button = QToolButton()

        button.setText(
            icon
        )

        button.setToolTip(
            tooltip
        )

        button.setFixedSize(
            42,
            40
        )

        button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        return button

    # =====================================================
    # LOADING OVERLAY
    # =====================================================

    def create_loading_overlay(self):

        self.loading_overlay = QFrame(
            self.central
        )

        self.loading_overlay.setObjectName(
            "LoadingOverlay"
        )

        layout = QVBoxLayout(
            self.loading_overlay
        )

        layout.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.setSpacing(
            14
        )

        # =================================================
        # LOGO
        # =================================================

        logo = QLabel()

        logo_path = self.resource_path(
            "assets/logo.png"
        )

        if os.path.exists(
            logo_path
        ):

            pixmap = QPixmap(
                logo_path
            )

            pixmap = pixmap.scaled(
                180,
                80,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            logo.setPixmap(
                pixmap
            )

        logo.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            logo
        )

        # =================================================
        # TITLE
        # =================================================

        title = QLabel(
            "REVENUE TERMINAL"
        )

        title.setObjectName(
            "LoadingTitle"
        )

        title.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            title
        )

        # =================================================
        # TEXT
        # =================================================

        self.loading_text = QLabel(
            "Loading Revenue Terminal..."
        )

        self.loading_text.setObjectName(
            "LoadingText"
        )

        self.loading_text.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            self.loading_text
        )

        # =================================================
        # PROGRESS
        # =================================================

        self.loading_progress = QProgressBar()

        self.loading_progress.setObjectName(
            "LoadingProgress"
        )

        self.loading_progress.setFixedWidth(
            340
        )

        self.loading_progress.setFixedHeight(
            5
        )

        self.loading_progress.setRange(
            0,
            100
        )

        self.loading_progress.setValue(
            0
        )

        self.loading_progress.setTextVisible(
            False
        )

        layout.addWidget(
            self.loading_progress,
            alignment=Qt.AlignmentFlag.AlignCenter
        )

        # =================================================
        # VERSION
        # =================================================

        version = QLabel(
            f"Version {APP_VERSION}"
        )

        version.setObjectName(
            "LoadingVersion"
        )

        version.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        layout.addWidget(
            version
        )

        self.loading_overlay.setGeometry(
            self.central.rect()
        )

        self.loading_overlay.raise_()

    # =====================================================
    # FULLSCREEN EXIT BUTTON
    # =====================================================

    def create_fullscreen_exit_button(self):

        self.fullscreen_exit_button = QPushButton(
            "✕  Exit Fullscreen"
        )

        self.fullscreen_exit_button.setObjectName(
            "FullscreenExitButton"
        )

        self.fullscreen_exit_button.setCursor(
            Qt.CursorShape.PointingHandCursor
        )

        self.fullscreen_exit_button.setFixedHeight(
            42
        )

        self.fullscreen_exit_button.setMinimumWidth(
            165
        )

        self.fullscreen_exit_button.clicked.connect(
            self.toggle_fullscreen
        )

        self.fullscreen_exit_button.setParent(
            self.central
        )

        self.fullscreen_exit_button.hide()

    # =====================================================
    # STYLES
    # =====================================================

    def setup_styles(self):

        self.setStyleSheet(
            """

            /* =================================================
               APPLICATION
               ================================================= */

            QMainWindow {
                background: #081827;
            }

            QWidget#CentralWidget {
                background: #081827;
            }


            /* =================================================
               CUSTOM TITLE BAR
               ================================================= */

            QFrame#CustomTitleBar {
                background: #111111;
                border-bottom: 1px solid #292929;
            }

            QLabel#WindowBrand {
                color: #d8d8d8;
                font-family: "Segoe UI";
                font-size: 11px;
                font-weight: 700;
                letter-spacing: 1px;
            }

            QLabel#WindowSeparator {
                color: #555555;
                font-size: 12px;
            }

            QLabel#WindowModule {
                color: #a8a8a8;
                font-family: "Segoe UI";
                font-size: 11px;
                font-weight: 500;
            }

            QLabel#WindowVersion {
                color: #777777;
                font-family: "Segoe UI";
                font-size: 10px;
                margin-right: 8px;
            }

            QPushButton#WindowButton {
                background: transparent;
                color: #cfcfcf;
                border: none;
                border-radius: 4px;
                font-family: "Segoe UI";
                font-size: 17px;
                font-weight: 400;
            }

            QPushButton#WindowButton:hover {
                background: #292929;
                color: #ffffff;
            }

            QPushButton#WindowButton:pressed {
                background: #383838;
            }

            QPushButton#CloseWindowButton:hover {
                background: #c42b2b;
                color: #ffffff;
            }

            QPushButton#CloseWindowButton:pressed {
                background: #941d1d;
                color: #ffffff;
            }


            /* =================================================
               MAIN HEADER
               ================================================= */

            QFrame#Header {
                background: #101010;
                border-bottom: 1px solid #c9a84c;
            }

            QFrame#HeaderDivider {
                background: #535353;
                min-width: 1px;
                max-width: 1px;
            }

            QLabel#HeaderTitle {
                color: #ffffff;
                font-family: "Segoe UI";
                font-size: 28px;
                font-weight: 700;
            }

            QLabel#HeaderSubtitle {
                color: #c9a84c;
                font-family: "Segoe UI";
                font-size: 14px;
                font-weight: 500;
            }


            /* =================================================
               CONNECTION
               ================================================= */

            QFrame#ConnectionBadge {
                background: #302911;
                border: 1px solid #645522;
                border-radius: 20px;
            }

            QLabel#ConnectionText {
                color: #ffffff;
                font-family: "Segoe UI";
                font-size: 12px;
                font-weight: 600;
            }

            QLabel#ConnectionDot {
                color: #d4a72c;
                font-size: 12px;
            }


            /* =================================================
               VERSION
               ================================================= */

            QFrame#VersionBadge {
                background: #1b1b1b;
                border: 1px solid #383838;
                border-radius: 10px;
                min-width: 65px;
            }

            QLabel#VersionLabel {
                color: #858585;
                font-family: "Segoe UI";
                font-size: 8px;
                font-weight: 600;
            }

            QLabel#VersionValue {
                color: #ffffff;
                font-family: "Segoe UI";
                font-size: 13px;
                font-weight: 700;
            }


            /* =================================================
               FULLSCREEN HEADER BUTTON
               ================================================= */

            QPushButton#HeaderButton {
                background: #1b1b1b;
                color: #ffffff;
                border: 1px solid #444444;
                border-radius: 9px;
                font-size: 22px;
            }

            QPushButton#HeaderButton:hover {
                background: #2c2c2c;
                border: 1px solid #c9a84c;
            }

            QPushButton#HeaderButton:pressed {
                background: #111111;
            }


            /* =================================================
               NAVIGATION
               ================================================= */

            QFrame#Navigation {
                background: #171717;
                border-bottom: 1px solid #2d2d2d;
            }

            QToolButton {
                background: transparent;
                color: #dddddd;
                border: none;
                border-radius: 7px;
                font-size: 20px;
            }

            QToolButton:hover {
                background: #2b2b2b;
                color: #ffffff;
            }

            QToolButton:pressed {
                background: #343434;
            }

            QFrame#NavSeparator {
                background: #3a3a3a;
                min-width: 1px;
                max-width: 1px;
                margin-left: 8px;
                margin-right: 8px;
            }

            QLabel#CurrentPage {
                color: #ffffff;
                font-family: "Segoe UI";
                font-size: 14px;
                font-weight: 600;
                padding-left: 5px;
            }

            QLabel#NavigationStatus {
                color: #9d9d9d;
                font-family: "Segoe UI";
                font-size: 12px;
            }


            /* =================================================
               WEB BROWSER
               ================================================= */

            QWebEngineView#RevenueBrowser {
                background: #ffffff;
                border: none;
            }


            /* =================================================
               LOADING
               ================================================= */

            QFrame#LoadingOverlay {
                background: #101010;
            }

            QLabel#LoadingTitle {
                color: #ffffff;
                font-family: "Segoe UI";
                font-size: 27px;
                font-weight: 700;
            }

            QLabel#LoadingText {
                color: #b9b9b9;
                font-family: "Segoe UI";
                font-size: 14px;
            }

            QLabel#LoadingVersion {
                color: #686868;
                font-family: "Segoe UI";
                font-size: 11px;
            }

            QProgressBar#LoadingProgress {
                background: #292929;
                border: none;
                border-radius: 3px;
            }

            QProgressBar#LoadingProgress::chunk {
                background: #c9a84c;
                border-radius: 3px;
            }


            /* =================================================
               FULLSCREEN EXIT
               ================================================= */

            QPushButton#FullscreenExitButton {
                background: #101010;
                color: #ffffff;
                border: 1px solid #c9a84c;
                border-radius: 8px;
                padding-left: 16px;
                padding-right: 16px;
                font-family: "Segoe UI";
                font-size: 12px;
                font-weight: 600;
            }

            QPushButton#FullscreenExitButton:hover {
                background: #c9a84c;
                color: #111111;
            }

            QPushButton#FullscreenExitButton:pressed {
                background: #a98b39;
                color: #111111;
            }

            """
        )

    # =====================================================
    # TIMERS
    # =====================================================

    def setup_timers(self):

        # -------------------------------------------------
        # ONLY CLOCK TIMER
        #
        # There is intentionally NO automatic web reload.
        #
        # There is intentionally NO QThread.
        # -------------------------------------------------

        self.clock_timer = QTimer(
            self
        )

        self.clock_timer.setInterval(
            1000
        )

        self.clock_timer.timeout.connect(
            self.update_clock
        )

        self.clock_timer.start()

        self.update_clock()

    # =====================================================
    # CLOCK
    # =====================================================

    def update_clock(self):

        if self.closing:

            return

        now = datetime.now()

        self.clock.setText(
            now.strftime(
                "%d %b %Y\n%I:%M:%S %p"
            )
        )

    # =====================================================
    # LOAD APPLICATION
    # =====================================================

    def load_application(self):

        if self.closing:

            return

        self.stack.setCurrentWidget(
            self.browser
        )

        self.set_connection_status(
            "Connecting...",
            "connecting"
        )

        self.navigation_status.setText(
            "Opening Revenue Terminal..."
        )

        self.show_loading(
            "Loading Revenue Terminal..."
        )

        # -------------------------------------------------
        # IMPORTANT
        #
        # We DO NOT:
        #
        # - run requests.get()
        # - create QThread
        # - check the website separately
        # - reload repeatedly
        #
        # The QWebEngine browser loads the actual website.
        # -------------------------------------------------

        self.browser.setUrl(
            QUrl(
                APP_URL
            )
        )

    # =====================================================
    # RETRY
    # =====================================================

    def retry_loading(self):

        if self.closing:

            return

        self.page_loaded_once = False

        self.manual_refresh = False

        self.browser_loading = False

        self.stack.setCurrentWidget(
            self.browser
        )

        self.show_loading(
            "Connecting to Revenue Terminal..."
        )

        self.set_connection_status(
            "Connecting...",
            "connecting"
        )

        self.navigation_status.setText(
            "Connecting..."
        )

        self.browser.setUrl(
            QUrl(
                APP_URL
            )
        )

    # =====================================================
    # REFRESH
    # =====================================================

    def refresh_application(self):

        if self.closing:

            return

        # -------------------------------------------------
        # Don't start another reload if one is already
        # running.
        # -------------------------------------------------

        if self.browser_loading:

            return

        self.manual_refresh = True

        self.refresh_button.setEnabled(
            False
        )

        self.set_connection_status(
            "Refreshing...",
            "connecting"
        )

        self.navigation_status.setText(
            "Refreshing Revenue Terminal..."
        )

        self.show_loading(
            "Refreshing Revenue Terminal..."
        )

        # -------------------------------------------------
        # ONLY ONE RELOAD
        # -------------------------------------------------

        self.browser.reload()

        # -------------------------------------------------
        # Safety timeout
        #
        # This only re-enables the button.
        #
        # It DOES NOT reload again.
        # -------------------------------------------------

        QTimer.singleShot(
            20000,
            self.refresh_timeout
        )

    # =====================================================
    # REFRESH TIMEOUT
    # =====================================================

    def refresh_timeout(self):

        if self.closing:

            return

        self.refresh_button.setEnabled(
            True
        )

        if self.browser_loading:

            self.navigation_status.setText(
                "Still loading Revenue Terminal..."
            )

    # =====================================================
    # BROWSER LOAD STARTED
    # =====================================================

    def browser_load_started(self):

        if self.closing:

            return

        self.browser_loading = True

        self.loading_progress.setValue(
            0
        )

        if self.manual_refresh:

            message = (
                "Refreshing Revenue Terminal..."
            )

        else:

            message = (
                "Loading Revenue Terminal..."
            )

        self.loading_text.setText(
            message
        )

        self.show_loading(
            message
        )

        self.set_connection_status(
            "Connecting...",
            "connecting"
        )

        self.navigation_status.setText(
            "Loading Revenue Terminal..."
        )

    # =====================================================
    # BROWSER PROGRESS
    # =====================================================

    def browser_load_progress(
        self,
        progress
    ):

        if self.closing:

            return

        self.loading_progress.setValue(
            progress
        )

    # =====================================================
    # BROWSER LOAD FINISHED
    # =====================================================

    def browser_load_finished(
        self,
        success
    ):

        if self.closing:

            return

        self.browser_loading = False

        self.refresh_button.setEnabled(
            True
        )

        # =================================================
        # SUCCESS
        # =================================================

        if success:

            self.page_loaded_once = True

            self.manual_refresh = False

            self.hide_loading()

            self.stack.setCurrentWidget(
                self.browser
            )

            self.set_connection_status(
                "Connected",
                "connected"
            )

            self.navigation_status.setText(
                "Revenue Terminal ready"
            )

            return

        # =================================================
        # ERROR
        # =================================================

        self.manual_refresh = False

        self.set_connection_status(
            "Connection error",
            "error"
        )

        self.navigation_status.setText(
            "Unable to load Revenue Terminal"
        )

        self.show_error()

    # =====================================================
    # LOADING SHOW
    # =====================================================

    def show_loading(
        self,
        message
    ):

        if self.closing:

            return

        self.loading_text.setText(
            message
        )

        self.loading_overlay.setGeometry(
            self.central.rect()
        )

        self.loading_overlay.show()

        self.loading_overlay.raise_()

    # =====================================================
    # LOADING HIDE
    # =====================================================

    def hide_loading(self):

        if hasattr(
            self,
            "loading_overlay"
        ):

            self.loading_overlay.hide()

    # =====================================================
    # CONNECTION STATUS
    # =====================================================

    def set_connection_status(
        self,
        text,
        state
    ):

        if self.closing:

            return

        self.connection_text.setText(
            text
        )

        # =================================================
        # CONNECTED
        # =================================================

        if state == "connected":

            self.connection_dot.setStyleSheet(
                """
                color: #35d07f;
                font-size: 12px;
                """
            )

            self.connection_badge.setStyleSheet(
                """
                QFrame {
                    background: #102b2b;
                    border: 1px solid #275454;
                    border-radius: 20px;
                }
                """
            )

        # =================================================
        # OFFLINE
        # =================================================

        elif state == "offline":

            self.connection_dot.setStyleSheet(
                """
                color: #f5b642;
                font-size: 12px;
                """
            )

            self.connection_badge.setStyleSheet(
                """
                QFrame {
                    background: #382c12;
                    border: 1px solid #705d28;
                    border-radius: 20px;
                }
                """
            )

        # =================================================
        # ERROR
        # =================================================

        elif state == "error":

            self.connection_dot.setStyleSheet(
                """
                color: #ff5c5c;
                font-size: 12px;
                """
            )

            self.connection_badge.setStyleSheet(
                """
                QFrame {
                    background: #39191c;
                    border: 1px solid #6a2b30;
                    border-radius: 20px;
                }
                """
            )

        # =================================================
        # CONNECTING
        # =================================================

        else:

            self.connection_dot.setStyleSheet(
                """
                color: #d4a72c;
                font-size: 12px;
                """
            )

            self.connection_badge.setStyleSheet(
                """
                QFrame {
                    background: #302911;
                    border: 1px solid #645522;
                    border-radius: 20px;
                }
                """
            )

    # =====================================================
    # URL SECURITY
    # =====================================================

    def handle_url_change(
        self,
        url
    ):

        if self.closing:

            return

        host = url.host()

        if not host:

            return

        # -------------------------------------------------
        # Allow Revenue Terminal domain.
        # -------------------------------------------------

        allowed = (
            host == APP_DOMAIN
            or
            host.endswith(
                "." + APP_DOMAIN
            )
        )

        if allowed:

            return

        # -------------------------------------------------
        # Prevent leaving approved application.
        # -------------------------------------------------

        self.browser.stop()

        QTimer.singleShot(
            100,
            self.return_to_revenue_terminal
        )

    # =====================================================
    # RETURN TO REVENUE TERMINAL
    # =====================================================

    def return_to_revenue_terminal(self):

        if self.closing:

            return

        self.browser.setUrl(
            QUrl(
                APP_URL
            )
        )

    # =====================================================
    # BACK
    # =====================================================

    def go_back(self):

        if self.browser.history().canGoBack():

            self.browser.back()

    # =====================================================
    # FORWARD
    # =====================================================

    def go_forward(self):

        if self.browser.history().canGoForward():

            self.browser.forward()

    # =====================================================
    # OFFLINE
    # =====================================================

    def show_offline(self):

        if self.closing:

            return

        self.hide_loading()

        self.stack.setCurrentWidget(
            self.offline_screen
        )

        self.navigation_status.setText(
            "No internet connection"
        )

        self.set_connection_status(
            "Offline",
            "offline"
        )

    # =====================================================
    # ERROR
    # =====================================================

    def show_error(self):

        if self.closing:

            return

        self.hide_loading()

        self.stack.setCurrentWidget(
            self.error_screen
        )

        self.navigation_status.setText(
            "Revenue Terminal unavailable"
        )

        self.set_connection_status(
            "Connection error",
            "error"
        )

    # =====================================================
    # RENDER PROCESS CRASH
    # =====================================================

    def render_process_terminated(
        self,
        termination_status,
        exit_code
    ):

        if self.closing:

            return

        self.browser_loading = False

        self.refresh_button.setEnabled(
            True
        )

        self.set_connection_status(
            "Recovering...",
            "connecting"
        )

        self.navigation_status.setText(
            "Recovering Revenue Terminal..."
        )

        self.show_loading(
            "Recovering Revenue Terminal..."
        )

        QTimer.singleShot(
            700,
            self.recover_browser
        )

    # =====================================================
    # RECOVER BROWSER
    # =====================================================

    def recover_browser(self):

        if self.closing:

            return

        self.manual_refresh = False

        self.page_loaded_once = False

        self.browser.setUrl(
            QUrl(
                APP_URL
            )
        )

    # =====================================================
    # MAXIMIZE / RESTORE
    # =====================================================

    def toggle_maximize(self):

        if self.fullscreen:

            return

        if self.isMaximized():

            self.showNormal()

            self.title_bar.maximize_button.setText(
                "□"
            )

            self.title_bar.maximize_button.setToolTip(
                "Maximize"
            )

        else:

            self.showMaximized()

            self.title_bar.maximize_button.setText(
                "❐"
            )

            self.title_bar.maximize_button.setToolTip(
                "Restore"
            )

    # =====================================================
    # FULLSCREEN
    # =====================================================

    def toggle_fullscreen(self):

        if self.closing:

            return

        # =================================================
        # EXIT
        # =================================================

        if self.fullscreen:

            self.fullscreen = False

            self.showNormal()

            self.title_bar.show()

            self.header.show()

            self.navigation.show()

            self.fullscreen_exit_button.hide()

            self.title_bar.raise_()

            return

        # =================================================
        # ENTER
        # =================================================

        self.fullscreen = True

        self.showFullScreen()

        self.title_bar.hide()

        self.header.hide()

        self.navigation.hide()

        self.fullscreen_exit_button.show()

        self.fullscreen_exit_button.raise_()

        self.position_fullscreen_button()

    # =====================================================
    # FULLSCREEN BUTTON POSITION
    # =====================================================

    def position_fullscreen_button(self):

        if not self.fullscreen:

            return

        if not hasattr(
            self,
            "fullscreen_exit_button"
        ):

            return

        button_width = (
            self.fullscreen_exit_button.width()
        )

        x = (
            self.central.width()
            - button_width
            - 25
        )

        y = 20

        self.fullscreen_exit_button.move(
            x,
            y
        )

        self.fullscreen_exit_button.raise_()

    # =====================================================
    # RESIZE EVENT
    # =====================================================

    def resizeEvent(
        self,
        event
    ):

        super().resizeEvent(
            event
        )

        if hasattr(
            self,
            "loading_overlay"
        ):

            self.loading_overlay.setGeometry(
                self.central.rect()
            )

        if self.fullscreen:

            self.position_fullscreen_button()

    # =====================================================
    # KEYBOARD SHORTCUTS
    # =====================================================

    def keyPressEvent(
        self,
        event
    ):

        # =================================================
        # ESC
        # =================================================

        if (
            event.key()
            == Qt.Key.Key_Escape
        ):

            if self.fullscreen:

                self.toggle_fullscreen()

                event.accept()

                return

        # =================================================
        # F11
        # =================================================

        if (
            event.key()
            == Qt.Key.Key_F11
        ):

            self.toggle_fullscreen()

            event.accept()

            return

        # =================================================
        # CTRL + R
        # =================================================

        if (
            event.key()
            == Qt.Key.Key_R
            and
            event.modifiers()
            & Qt.KeyboardModifier.ControlModifier
        ):

            self.refresh_application()

            event.accept()

            return

        # =================================================
        # ALT + LEFT
        # =================================================

        if (
            event.key()
            == Qt.Key.Key_Left
            and
            event.modifiers()
            & Qt.KeyboardModifier.AltModifier
        ):

            self.go_back()

            event.accept()

            return

        # =================================================
        # ALT + RIGHT
        # =================================================

        if (
            event.key()
            == Qt.Key.Key_Right
            and
            event.modifiers()
            & Qt.KeyboardModifier.AltModifier
        ):

            self.go_forward()

            event.accept()

            return

        super().keyPressEvent(
            event
        )

    # =====================================================
    # CLOSE
    # =====================================================

    def closeEvent(
        self,
        event
    ):

        # -------------------------------------------------
        # FIRST mark application as closing.
        #
        # This prevents WebEngine/timer callbacks from
        # trying to update widgets during shutdown.
        # -------------------------------------------------

        self.closing = True

        # -------------------------------------------------
        # Stop clock
        # -------------------------------------------------

        try:

            self.clock_timer.stop()

        except Exception:

            pass

        # -------------------------------------------------
        # Stop browser
        # -------------------------------------------------

        try:

            self.browser.stop()

        except Exception:

            pass

        # -------------------------------------------------
        # Hide loading
        # -------------------------------------------------

        try:

            self.loading_overlay.hide()

        except Exception:

            pass

        # -------------------------------------------------
        # IMPORTANT
        #
        # DO NOT manually delete:
        #
        # self.profile
        #
        # DO NOT use:
        #
        # self.connection_thread
        #
        # There is no connection thread in this version.
        #
        # Qt will safely clean up the WebEngine objects.
        # -------------------------------------------------

        event.accept()

if __name__ == "__main__":

    main()