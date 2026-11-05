import tkinter as tk
from tkinter import messagebox

from ui.windows.launcher_window import LauncherWindow


class Application:
    def __init__(self):
        self.root = tk.Tk()
        self.root.withdraw()

        self.launcher = None
        self.overlay = None
        self.settings = None

        self.view_mode = "Simple"

        self.open_launcher()

    def open_launcher(self):
        if self.launcher is not None:
            if self.launcher.window.winfo_exists():
                self.launcher.window.lift()
                self.launcher.window.focus_force()
                return

        self.launcher = LauncherWindow(
            master=self.root,
            on_launch=self.launch_overlay,
            on_settings=self.open_settings,
            on_view_mode_change=self.change_view_mode
        )

    def launch_overlay(self):
        # We'll connect this to the real overlay window next.
        messagebox.showinfo(
            "Launch",
            "The overlay launch function is working!"
        )

    def open_settings(self):
        # We'll connect this to the real settings window next.
        messagebox.showinfo(
            "Settings",
            "The settings function is working!"
        )

    def change_view_mode(self, mode):
        self.view_mode = mode
        print(f"View mode changed to: {mode}")

    def run(self):
        self.root.mainloop()