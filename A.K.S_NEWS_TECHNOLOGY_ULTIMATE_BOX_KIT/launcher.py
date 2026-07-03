# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from config import *

class Launcher(ctk.CTk):
    def __init__(self, on_finish):
        super().__init__()
        self.on_finish = on_finish

        self.title(f"{APP_NAME} - Loading")
        self.geometry("400x300")
        self.overrideredirect(True)

        # Center on screen
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (400 // 2)
        y = (screen_height // 2) - (300 // 2)
        self.geometry(f"+{x}+{y}")

        self.configure(fg_color=DARK_GREY)

        # UI Elements
        self.label = ctk.CTkLabel(self, text=APP_NAME, font=("Poppins", 16, "bold"), text_color=ORANGE)
        self.label.pack(pady=20)

        self.status_label = ctk.CTkLabel(self, text="Initialisation...", font=("Inter", 12), text_color=WHITE)
        self.status_label.pack(pady=10)

        self.progress = ctk.CTkProgressBar(self, width=300, progress_color=GREEN)
        self.progress.pack(pady=20)
        self.progress.set(0)

        self.after(500, self.update_progress)

    def update_progress(self):
        val = self.progress.get()
        if val < 1:
            self.progress.set(val + 0.05)
            self.after(100, self.update_progress)
        else:
            self.destroy()
            self.on_finish()
