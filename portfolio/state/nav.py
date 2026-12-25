"""Mobile navigation state."""

import reflex as rx


class NavState(rx.State):
    menu_open: bool = False

    @rx.event
    def toggle_menu(self):
        self.menu_open = not self.menu_open

    @rx.event
    def close_menu(self):
        self.menu_open = False

    @rx.event
    def handle_key(self, key: str):
        if key == "Escape":
            self.menu_open = False
