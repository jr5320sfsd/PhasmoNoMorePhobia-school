
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QComboBox,
)


class LauncherWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # Window configuration
        self.setWindowTitle("PhasmoNoMorePhobia")
        self.setMinimumSize(350, 290)
        self.resize(450, 350)

        # Initialize the interface
        self.init_ui()

    def init_ui(self):

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 12, 10)
        main_layout.setSpacing(12)

        # Application title
        self.title_label = QLabel("PhasmoNoMorePhobia")
        self.title_label.setObjectName("Title")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        main_layout.addWidget(self.title_label)

        # Add flexible space
        main_layout.addStretch(1)

        # Main launch button
        self.launch_button = QPushButton("LAUNCH")
        self.launch_button.setObjectName("LaunchButton")
        self.launch_button.setFixedSize(128, 62)

        main_layout.addWidget(
            self.launch_button,
            alignment=Qt.AlignmentFlag.AlignHCenter
        )

        # View mode section
        view_label = QLabel("View Mode")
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

        # Add flexible space
        main_layout.addStretch(1)

        # Bottom settings button
        bottom_layout = QHBoxLayout()
        bottom_layout.addStretch()

        self.settings_button = QPushButton("⚙")
        self.settings_button.setObjectName("SettingsButton")
        self.settings_button.setFixedSize(42, 42)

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
                background-color: #303030;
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

            QPushButton#LaunchButton {
                background-color: qlineargradient(
                    x1: 0, y1: 0,
                    x2: 1, y2: 1,
                    stop: 0 #D000FF,
                    stop: 1 #A000D8
                );

                color: white;
                font-size: 18pt;
                font-weight: bold;

                border: 2px solid #E04AFF;
                border-radius: 10px;

                padding: 5px;
            }

            QPushButton#LaunchButton:hover {
                background-color: #D52BFF;
                border: 2px solid #F080FF;
            }

            QPushButton#LaunchButton:pressed {
                background-color: #8500B5;
                padding-top: 8px;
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

            QComboBox#ViewSelector QAbstractItemView {
                background-color: #C8C8C8;
                color: black;
                selection-background-color: #A000D8;
                selection-color: white;
            }

            QPushButton#SettingsButton {
                background-color: #151515;
                color: black;

                font-size: 25pt;

                border: none;
                border-radius: 10px;
            }

            QPushButton#SettingsButton:hover {
                background-color: #454545;
                color: white;
            }

            QPushButton#SettingsButton:pressed {
                background-color: #202020;
            }

        """)
