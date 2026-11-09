import subprocess

import psutil

from pathlib import Path
from PySide6.QtCore import QObject, QTimer, Signal

from phasmonomorephobia.config.game import (
    GAME_EXE,
    GAME_PROCESS_NAME,
    GAME_WORKING_DIRECTORY,
)


class GameController(QObject):

    # Signals
    game_ready = Signal(int)
    status_changed = Signal(str)
    error_occurred = Signal(str)

    def __init__(self):
        super().__init__()

        self.launch_process = None
        self.wait_timer = QTimer(self)
        self.wait_timer.setInterval(1000)
        self.wait_timer.timeout.connect(self.check_game)

        self.wait_elapsed = 0
        self.wait_timeout = 120

    # --------------------------------------------------
    # PROCESS DETECTION
    # --------------------------------------------------

    def find_game_process(self):

        for process in psutil.process_iter(["pid", "name"]):
            try:
                if process.info["name"] == GAME_PROCESS_NAME:
                    return process.info["pid"]

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        return None

    # --------------------------------------------------
    # START OR ATTACH
    # --------------------------------------------------

    def start_or_attach(self):

        # Check whether the game is already running
        process_id = self.find_game_process()

        if process_id is not None:
            self.status_changed.emit("Attaching to Phasmophobia...")
            self.on_game_ready(process_id)
            return

        # Verify the executable exists
        if not GAME_EXE.is_file():
            self.error_occurred.emit(
                f"Could not find Phasmophobia.exe:\n{GAME_EXE}"
            )
            return

        # Launch the game
        try:
            self.status_changed.emit("Launching Phasmophobia...")

            self.launch_process = subprocess.Popen(
                [str(GAME_EXE)],
                cwd=str(GAME_WORKING_DIRECTORY)
            )

            self.wait_elapsed = 0
            self.wait_timer.start()

        except OSError as error:
            self.error_occurred.emit(
                f"Failed to launch Phasmophobia:\n{error}"
            )

    # --------------------------------------------------
    # WAIT FOR GAME
    # --------------------------------------------------

    def check_game(self):

        process_id = self.find_game_process()

        if process_id is not None:
            self.wait_timer.stop()
            self.on_game_ready(process_id)
            return

        self.wait_elapsed += 1

        if self.wait_elapsed >= self.wait_timeout:
            self.wait_timer.stop()

            self.error_occurred.emit(
                "Phasmophobia did not start within 120 seconds."
            )

    # --------------------------------------------------
    # GAME READY
    # --------------------------------------------------

    def on_game_ready(self, process_id):

        self.status_changed.emit("Phasmophobia attached!")

        self.game_ready.emit(process_id)