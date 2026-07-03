# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from config import *
from launcher import Launcher
import ui.dashboard as db

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title(APP_NAME)
        self.geometry("1100x700")

        # UI Colors
        self.configure(fg_color="#1A1A1A")

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0, fg_color="#2B2B2B")
        self.sidebar.pack(side="left", fill="y")

        self.logo_label = ctk.CTkLabel(self.sidebar, text="A.K.S TECH", font=("Poppins", 20, "bold"), text_color=ORANGE)
        self.logo_label.pack(pady=20)

        # Content Area
        self.content = ctk.CTkFrame(self, fg_color="transparent")
        self.content.pack(side="right", expand=True, fill="both", padx=20, pady=20)

        self.show_dashboard()

    def show_dashboard(self):
        for widget in self.content.winfo_children():
            widget.destroy()

        self.dash = db.Dashboard(self.content, fg_color="transparent")
        self.dash.pack(expand=True, fill="both")

def start_app():
    app = MainApp()
    app.mainloop()

if __name__ == "__main__":
    launcher = Launcher(on_finish=start_app)
    launcher.mainloop()
