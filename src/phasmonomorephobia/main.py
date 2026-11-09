import sys
from pathlib import Path

from PySide6.QtGui import QFontDatabase
from PySide6.QtWidgets import QApplication

from phasmonomorephobia.launcher.window import LauncherWindow


def load_fonts():
    """Load the application's custom fonts."""

    font_dir = Path(__file__).parent / "resources" / "fonts"

    regular_font = font_dir / "Signika-Regular.ttf"
    bold_font = font_dir / "Signika-Bold.ttf"

    regular_id = QFontDatabase.addApplicationFont(str(regular_font))
    bold_id = QFontDatabase.addApplicationFont(str(bold_font))

    if regular_id == -1:
        print("Warning: Could not load Signika Regular.")

    if bold_id == -1:
        print("Warning: Could not load Signika Bold.")


def main():
    app = QApplication(sys.argv)

    app.setApplicationName("PhasmoNoMorePhobia")
    app.setOrganizationName("PhasmoNoMorePhobia")

    # Load custom fonts before creating the UI
    load_fonts()

    # Set the default application font
    app.setFont("Signika")

    launcher = LauncherWindow()
    launcher.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()