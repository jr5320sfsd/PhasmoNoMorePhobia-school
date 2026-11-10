import ctypes
import win32gui
import win32con
import win32process
from ctypes import wintypes
from PySide6.QtCore import QObject, QTimer
from phasmonomorephobia.overlay.window import OverlayWindow


class OverlayManager(QObject):
    def __init__(self):
        super().__init__()

        # Create the overlay window
        self.overlay = OverlayWindow()

        # Game process ID
        self.game_process_id = None

        # Windows API
        self.user32 = ctypes.WinDLL("user32", use_last_error=True)

        self.user32.GetForegroundWindow.restype = wintypes.HWND

        self.user32.GetWindowThreadProcessId.argtypes = [
            wintypes.HWND,
            ctypes.POINTER(wintypes.DWORD)
        ]

        self.user32.GetWindowThreadProcessId.restype = wintypes.DWORD

        self.user32.GetWindowRect.argtypes = [
            wintypes.HWND,
            ctypes.POINTER(wintypes.RECT)
        ]

        self.user32.GetWindowRect.restype = wintypes.BOOL

        # Timer to monitor the active window
        self.check_timer = QTimer(self)
        self.check_timer.setInterval(200)
        self.check_timer.timeout.connect(self.check_foreground_window)

    # --------------------------------------------------
    # GAME CONNECTION
    # --------------------------------------------------

    def attach_to_game(self, process_id):

        self.game_process_id = process_id

        self.overlay.set_status("Attached and Ready")

        self.check_timer.start()

    # --------------------------------------------------
    # FOREGROUND WINDOW DETECTION
    # --------------------------------------------------

    def check_foreground_window(self):

        if self.game_process_id is None:
            return

        foreground_window = self.user32.GetForegroundWindow()

        if not foreground_window:
            self.overlay.hide()
            return

        process_id = wintypes.DWORD()

        self.user32.GetWindowThreadProcessId(
            foreground_window,
            ctypes.byref(process_id)
        )

        # Check whether Phasmophobia is active
        if process_id.value == self.game_process_id:

            self.position_overlay(foreground_window)

            if not self.overlay.isVisible():
                self.overlay.show()

            self.overlay.raise_()

        else:
            self.overlay.hide()

    # --------------------------------------------------
    # OVERLAY POSITIONING
    # --------------------------------------------------

    def position_overlay(self, game_window):

        rect = wintypes.RECT()

        success = self.user32.GetWindowRect(
            game_window,
            ctypes.byref(rect)
        )

        if not success:
            return

        overlay_width = self.overlay.width()

        # Position overlay near the top-right corner
        x = rect.right - overlay_width - 20
        y = rect.top + 20

        self.overlay.move(x, y)

    # --------------------------------------------------
    # CLEANUP
    # --------------------------------------------------

    def stop(self):

        self.check_timer.stop()
        self.overlay.hide()
        self.game_process_id = None
    
    def focus_game(self, process_id):
        game_window = None

        def callback(hwnd, _):
            nonlocal game_window

            if not win32gui.IsWindowVisible(hwnd):
                return

            _, window_pid = win32process.GetWindowThreadProcessId(hwnd)

            if window_pid == process_id:
                game_window = hwnd

        win32gui.EnumWindows(callback, None)

        if game_window:
            if win32gui.IsIconic(game_window):
                win32gui.ShowWindow(
                    game_window,
                    win32con.SW_RESTORE
                )

            win32gui.SetForegroundWindow(game_window)