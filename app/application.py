import os
import webview

from app.api import API


class Application:
    def __init__(self):
        self.api = API(self)

        self.launcher = None
        self.overlay = None
        self.settings = None

        self.view_mode = "Simple"

    def open_launcher(self):
        frontend_path = os.path.abspath(
            "frontend/launcher/index.html"
        )

        self.launcher = webview.create_window(
            title="PhasmoNoMorePhobia",
            url=frontend_path,
            js_api=self.api,
            width=400,
            height=500,
            resizable=False,
            background_color="#373737"
        )

    def launch_overlay(self):
        print("Launching overlay...")

        # Connect your actual overlay functionality here.

        return True

    def open_settings(self):
        print("Opening settings...")

        # Connect your settings window here.

        return True

    def change_view_mode(self, mode):
        self.view_mode = mode

        print(f"View mode changed to: {mode}")

        return True

    def run(self):
        self.open_launcher()

        webview.start(debug=True)