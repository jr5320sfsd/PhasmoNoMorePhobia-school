from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
)


class OverlayWindow(QWidget):

    def __init__(self):
        super().__init__()

        # Window configuration
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
            | Qt.WindowType.WindowDoesNotAcceptFocus
        )

        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        self.setFixedSize(300, 75)

        self.init_ui()

    def init_ui(self):

        layout = QVBoxLayout(self)
        layout.setContentsMargins(12, 8, 12, 8)

        self.status_label = QLabel(
            "PhasmoNoMorePhobia"
        )

        self.status_label.setAlignment(
            Qt.AlignmentFlag.AlignCenter
        )

        self.status_label.setStyleSheet("""
            QLabel {
                color: white;
                font-family: "Signika";
                font-size: 15pt;
                font-weight: bold;
            }
        """)

        layout.addWidget(self.status_label)

        self.setStyleSheet("""
            QWidget {
                background-color: rgba(25, 25, 25, 220);
                border: 2px solid #A000D8;
                border-radius: 10px;
            }
        """)

    def set_status(self, message):
        self.status_label.setText(message)