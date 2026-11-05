import tkinter as tk
from tkinter import ttk


class LauncherWindow:
    def __init__(
        self,
        master,
        on_launch,
        on_settings,
        on_view_mode_change
    ):
        self.window = tk.Toplevel(master)

        self.on_launch = on_launch
        self.on_settings = on_settings
        self.on_view_mode_change = on_view_mode_change

        self.view_mode = tk.StringVar(value="Simple")

        self._setup_window()
        self._create_widgets()

    def _setup_window(self):
        self.window.title("PhasmoNoMorePhobia")
        self.window.geometry("300x260")
        self.window.resizable(False, False)

        self.window.protocol("WM_DELETE_WINDOW", self.close)

    def _create_widgets(self):
        # Main container
        main_frame = ttk.Frame(self.window, padding=20)
        main_frame.pack(fill="both", expand=True)

        # Application title
        title = ttk.Label(
            main_frame,
            text="PhasmoNoMorePhobia",
            font=("Arial", 16, "bold")
        )
        title.pack(pady=(10, 25))

        # Launch button
        launch_button = ttk.Button(
            main_frame,
            text="Launch",
            command=self.on_launch
        )
        launch_button.pack(fill="x", pady=5)

        # View mode label
        view_label = ttk.Label(
            main_frame,
            text="View Mode"
        )
        view_label.pack(pady=(15, 2))

        # View mode dropdown
        view_dropdown = ttk.Combobox(
            main_frame,
            textvariable=self.view_mode,
            values=["Simple", "Advanced"],
            state="readonly"
        )
        view_dropdown.pack(fill="x")

        view_dropdown.bind(
            "<<ComboboxSelected>>",
            self._view_mode_changed
        )

        # Settings button
        settings_button = ttk.Button(
            main_frame,
            text="Settings",
            command=self.on_settings
        )
        settings_button.pack(fill="x", pady=(15, 0))

    def _view_mode_changed(self, event=None):
        self.on_view_mode_change(self.view_mode.get())

    def close(self):
        self.window.destroy()