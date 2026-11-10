from pathlib import Path
from PySide6.QtCore import Qt, QSize, QEvent, QTimer
from PySide6.QtGui import QCursor, QPainterPath, QPen, QFont, QPainter, QIcon
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QComboBox,
    QMessageBox,
    QFrame,
    QGraphicsDropShadowEffect
)

from phasmonomorephobia.launcher.controller import GameController
from phasmonomorephobia.overlay.manager import OverlayManager

class OutlinedLabel(QLabel):
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        path = QPainterPath()

        font = self.font()
        metrics = painter.fontMetrics()

        text = self.text()

        text_width = metrics.horizontalAdvance(text)
        text_height = metrics.ascent()

        x = (self.width() - text_width) / 2
        y = (self.height() + text_height - metrics.descent()) / 2

        path.addText(x, y, font, text)

        # Draw black text outline
        pen = QPen(Qt.GlobalColor.black)
        pen.setWidth(4.5)
        pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)

        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawPath(path)

        # Draw white text fill
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(Qt.GlobalColor.white)
        painter.drawPath(path)

class LauncherWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # Window configuration
        self.setMinimumSize(350, 290)
        self.resize(350, 310)
        self.drag_position = None

        # Initialize the game controller
        self.game_controller = GameController()

        # Connect controller signals
        self.game_controller.status_changed.connect(self.update_status)
        self.game_controller.error_occurred.connect(self.show_error)
        self.game_controller.game_ready.connect(self.on_game_ready)

        # Initialize the overlay 
        self.overlay_manager = OverlayManager()
        self.overlay_active = False

        # Initialize the interface
        self.init_ui()

    def init_ui(self):

        # Central widget
        central_widget = QWidget()
        central_widget.setObjectName("CentralWidget")
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(12,8,12,10)
        main_layout.setSpacing(12)

        # Custom window controls
        top_bar = QHBoxLayout()
        top_bar.setSpacing(6)

        top_bar.addStretch()

        # Minimize button
        self.minimize_button = QPushButton("−")
        self.minimize_button.setObjectName("MinimizeButton")
        self.minimize_button.setFixedSize(15, 15)
        self.minimize_button.clicked.connect(self.showMinimized)

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(16)
        shadow.setOffset(0, 2)
        shadow.setColor(Qt.GlobalColor.black)

        self.minimize_button.setGraphicsEffect(shadow)
        self.minimize_button.installEventFilter(self)

        # Close button
        self.close_button = QPushButton("×")
        self.close_button.setObjectName("CloseButton")
        self.close_button.setFixedSize(15, 15)
        self.close_button.clicked.connect(self.close)

        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(16)
        shadow.setOffset(0, 2)
        shadow.setColor(Qt.GlobalColor.black)

        self.close_button.setGraphicsEffect(shadow)
        self.close_button.installEventFilter(self)

        top_bar.addWidget(self.minimize_button)
        top_bar.addWidget(self.close_button)

        main_layout.addLayout(top_bar)

        # Application title
        self.title_label = OutlinedLabel("PhasmoNoMorePhobia")
        self.title_label.setObjectName("Title")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout.addWidget(self.title_label)

        # Add flexible space
        main_layout.addStretch(1)

        # Main launch button
        self.launch_button = QPushButton()
        self.launch_button.setObjectName("LaunchButton")

        self.launch_button.setIcon(
            QIcon(str(
                Path(__file__).parent.parent
                / "resources" / "icons" / "launch.png"
            ))
        )

        self.launch_button.setIconSize(QSize(128, 70))
        self.launch_button.setFixedSize(128, 70)
        self.launch_button.clicked.connect(self.launch_game)
        self.launch_button.setProperty("mode", "launch")

        self.launch_button.installEventFilter(self)

        main_layout.addWidget(
            self.launch_button,
            alignment=Qt.AlignmentFlag.AlignHCenter
        )

        main_layout.addSpacing(5)

        # View mode section
        view_label = OutlinedLabel("View Mode")
        view_label.setObjectName("ViewLabel")
        view_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout.addWidget(view_label)

        # View mode selector
        self.view_selector = QComboBox()
        self.view_selector.setObjectName("ViewSelector")

        self.view_selector.addItems([
            "Simple",
            "Advanced",
            "Custom"
        ])

        self.view_selector.setFixedWidth(128)

        main_layout.addWidget(
            self.view_selector,
            alignment=Qt.AlignmentFlag.AlignHCenter
        )

        # View Mode hover message
        self.view_tooltip = QFrame(self)
        self.view_tooltip.setWindowFlags(
            Qt.WindowType.ToolTip
            | Qt.WindowType.FramelessWindowHint
        )

        self.view_tooltip.setObjectName("ViewTooltip")
        self.view_tooltip.hide()

        tooltip_layout = QVBoxLayout(self.view_tooltip)
        tooltip_layout.setContentsMargins(10, 6, 10, 6)

        self.view_tooltip_label = QLabel(
            "To edit view mode, close overlay"
        )

        self.view_tooltip_label.setObjectName("ViewTooltipLabel")
        tooltip_layout.addWidget(self.view_tooltip_label)

        self.view_tooltip.adjustSize()
        self.view_selector.installEventFilter(self)

        self.status_label = QLabel("Ready")
        self.status_label.setObjectName("StatusLabel")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(self.status_label)

        # Add flexible space
        main_layout.addStretch(1)

        # Bottom settings button
        bottom_layout = QHBoxLayout()
        bottom_layout.addStretch()

        self.settings_button = QPushButton("")
        self.settings_button.setObjectName("SettingsButton")
        self.settings_button.setFixedSize(42, 42)

        icon_path = (
            Path(__file__).parent.parent
            / "resources"
            / "icons"
            / "settings.png"
        )

        self.settings_button.setIcon(QIcon(str(icon_path)))
        self.settings_button.setIconSize(QSize(48, 48))
        self.settings_button.setFixedSize(48, 48)

        self.settings_button.installEventFilter(self)

        bottom_layout.addWidget(self.settings_button)

        main_layout.addLayout(bottom_layout)

        # Apply stylesheet
        self.apply_styles()

    # --------------------------------------------------
    # STYLING
    # --------------------------------------------------

    def apply_styles(self):

        self.setStyleSheet("""

            QMainWindow {
                background-color: transparent;
            }

            QWidget#CentralWidget {
                background-color: #303030;
                border-radius: 16px;

                border: 1.5px solid #101010;
                border-radius: 16px;
            }

            QPushButton#MinimizeButton {
                background-color: #FF642E;
                color: black;

                font-size: 11pt;
                font-weight: bold;

                border: none;
                border-radius: 7px;
            }

            QPushButton#MinimizeButton:hover {
                background-color: #FF8555;
            }

            QPushButton#CloseButton {
                background-color: #FF1744;
                color: #202020;

                font-size: 11pt;
                font-weight: bold;

                border: none;
                border-radius: 7px;
            }

            QPushButton#CloseButton:hover {
                background-color: #FF526F;
            }

            QWidget {
                font-family: "Signika";
                color: white;
            }

            QLabel#Title {
                font-size: 21pt;
                font-weight: bold;
                color: white;
            }

            QPushButton#LaunchButton[mode="launch"] {
                background-color: transparent;
            }

            QPushButton#LaunchButton[mode="close"] {
                background-color: transparent;
            }

            QLabel#ViewLabel {
                font-size: 11pt;
                color: white;
            }

            QComboBox#ViewSelector {
                background-color: #C8C8C8;
                color: black;

                font-size: 12pt;
                font-weight: bold;

                border: none;
                border-radius: 4px;

                padding: 2px 5px;
            }

            QComboBox#ViewSelector::drop-down {
                border: none;
                width: 22px;
            }

            QComboBox#ViewSelector::down-arrow {
                image: url("src/phasmonomorephobia/resources/icons/dropdown-arrow.png");
                width: 12px;
                height: 8px;
            }

            QComboBox#ViewSelector QAbstractItemView {
                background-color: #C8C8C8;
                color: black;
                selection-background-color: #A000D8;
                selection-color: white;
            }

            QComboBox#ViewSelector:disabled {
                background-color: #C8C8C8;
                color: #888888;
                border: 1px solid #444444;
            }

            QComboBox#ViewSelector:disabled::drop-down {
                background-color: #C8C8C8;
            }

            QComboBox#ViewSelector:disabled::down-arrow {
                opacity: 0.3;
            }

            QPushButton#SettingsButton {
                background-color: transparent;
                border: none;
                padding 0px;
            }

            QPushButton#SettingsButton:hover {
                background-color: transparent;
            }

            QPushButton#SettingsButton:pressed {
                background-color: #202020;
            }

            QLabel#StatusLabel {
                color: #A4A9B5;
                font-size: 10pt;
            }

            QFrame#ViewTooltip {
                background-color: #202020;
                border: 1px solid #A000D8;
                border-radius: 6px;
            }

            QLabel#ViewTooltipLabel {
                color: white;
                font-size: 10pt;
                font-weight: bold;
            }

        """)
    # --------------------------------------------------
    # GAME CONTROL
    # --------------------------------------------------

    def launch_game(self):
        # If the overlay is already active, close it
        if self.overlay_active:

            self.overlay_manager.stop()

            self.overlay_active = False
            self.view_selector.setEnabled(True)

            self.launch_button.setIcon(
                QIcon(str(
                    Path(__file__).parent.parent
                    / "resources" / "icons" / "launch.png"
                ))
            )
            self.status_label.setText("Overlay closed")
            self.launch_button.setProperty("mode", "launch")
            self.launch_button.style().unpolish(self.launch_button)
            self.launch_button.style().polish(self.launch_button)
            self.launch_button.update()

            self.view_tooltip.hide()
            return

        # Otherwise, launch or attach to Phasmophobia
        self.launch_button.setEnabled(False)
        self.status_label.setText("Checking Phasmophobia...")

        self.game_controller.start_or_attach()

    def update_status(self, message):
        self.status_label.setText(message)


    def show_error(self, message):
        self.launch_button.setEnabled(True)
        self.launch_button.setIcon(
            QIcon(str(
                Path(__file__).parent.parent
                / "resources" / "icons" / "launch.png"
            ))
        )

        self.status_label.setText("Launch failed")

        self.overlay_active = False

        QMessageBox.critical(
            self,
            "PhasmoNoMorePhobia",
            message
        )

    def closeEvent(self, event):
        self.overlay_manager.stop()
        event.accept()

    def on_game_ready(self, process_id):
        self.launch_button.setEnabled(True)

        # Update launcher status
        self.status_label.setText(
            f"Overlay launched! Proceed to game! (PID: {process_id})"
        )

        # Attach the overlay to Phasmophobia
        self.overlay_manager.attach_to_game(process_id)

        # Update button state
        self.overlay_active = True
        self.view_selector.setEnabled(False)
        self.launch_button.setIcon(
            QIcon(str(
                Path(__file__).parent.parent
                / "resources" / "icons" / "close.png"
            ))
        )
        self.launch_button.setProperty("mode", "close")
        self.launch_button.style().unpolish(self.launch_button)
        self.launch_button.style().polish(self.launch_button)
        self.launch_button.update()
        QTimer.singleShot(1000, lambda: self.overlay_manager.focus_game(process_id))

    def eventFilter(self, watched, event):
        # View Mode tooltip
        if watched == getattr(self, "view_selector", None) and self.overlay_active:

            if event.type() == QEvent.Type.Enter:
                self.view_tooltip.show()
                self.update_tooltip_position()

            elif event.type() == QEvent.Type.Leave:
                self.view_tooltip.hide()

            elif event.type() == QEvent.Type.MouseMove:
                self.update_tooltip_position()

        # Button hover effects
        button_sizes = {}

        settings_button = getattr(self, "settings_button", None)
        launch_button = getattr(self, "launch_button", None)

        if settings_button is not None:
            button_sizes[settings_button] = (48, 56)
        if launch_button is not None:
            button_sizes[launch_button] = (128, 120)

        if watched in button_sizes:

            normal_size, hover_size = button_sizes[watched]

            if event.type() == QEvent.Type.Enter:
                watched.setIconSize(QSize(hover_size, hover_size))

            elif event.type() == QEvent.Type.Leave:
                watched.setIconSize(QSize(normal_size, normal_size))

        return super().eventFilter(watched, event)

    def update_tooltip_position(self):
        cursor_position = QCursor.pos()
        self.view_tooltip.move(
            cursor_position.x() + 15,
            cursor_position.y() + 15
        )
    
    def mousePressEvent(self, event):
        if (
            event.button() == Qt.MouseButton.LeftButton
            and event.position().y() <= 35
            and event.position().x() < self.width() - 45
        ):
            self.drag_position = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )

            event.accept()
            return

        super().mousePressEvent(event)


    def mouseMoveEvent(self, event):
        if (
            self.drag_position is not None
            and event.buttons() & Qt.MouseButton.LeftButton
        ):
            self.move(
                event.globalPosition().toPoint()
                - self.drag_position
            )
            event.accept()
            return
        super().mouseMoveEvent(event)


    def mouseReleaseEvent(self, event):
        self.drag_position = None
        super().mouseReleaseEvent(event)