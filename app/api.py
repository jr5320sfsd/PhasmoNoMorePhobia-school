class API:
    def __init__(self, application):
        self.application = application

    def launch_overlay(self):
        return self.application.launch_overlay()

    def open_settings(self):
        return self.application.open_settings()

    def change_view_mode(self, mode):
        return self.application.change_view_mode(mode)