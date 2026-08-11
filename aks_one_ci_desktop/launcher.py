# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from PIL import Image
import os
import sys

from config import *

class Launcher(ctk.CTk):
    def __init__(self, on_finish):
        super().__init__()
        self.on_finish = on_finish

        self.title(f"{APP_NAME} - Loading")
        self.geometry("500x420")
        self.overrideredirect(True)

        # Center on screen
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (500 // 2)
        y = (screen_height // 2) - (420 // 2)
        self.geometry(f"+{x}+{y}")

        self.configure(fg_color=BLACK)

        # Set window icon if possible (cross-platform)
        try:
            if os.path.exists(ICON_PNG_PATH):
                icon_img = Image.open(ICON_PNG_PATH)
                photo = ctk.CTkImage(icon_img, size=(32, 32))
                self.iconphoto(True, photo._light_image)
        except Exception as e:
            print(f"Could not load launcher icon: {e}")

        # UI Elements
        # Logo
        try:
            if os.path.exists(LOGO_PATH):
                self.logo_img = ctk.CTkImage(Image.open(LOGO_PATH), size=(180, 180))
                self.logo_label = ctk.CTkLabel(self, image=self.logo_img, text="")
                self.logo_label.pack(pady=(20, 10))
        except Exception as e:
            print(f"Could not load launcher logo: {e}")

        self.label = ctk.CTkLabel(self, text="AKS ONE CI", font=("Poppins", 24, "bold"), text_color=ORANGE)
        self.label.pack(pady=5)

        self.motto_label = ctk.CTkLabel(self, text=f"« {MOTTO} »", font=("Poppins", 11, "italic"), text_color=YELLOW)
        self.motto_label.pack(pady=2)

        self.status_label = ctk.CTkLabel(self, text="Chargement des services...", font=("Inter", 11), text_color=WHITE)
        self.status_label.pack(pady=(15, 5))

        self.progress = ctk.CTkProgressBar(self, width=400, progress_color=ORANGE, fg_color="#333333", height=8)
        self.progress.pack(pady=10)
        self.progress.set(0)

        self.copyright_label = ctk.CTkLabel(self, text="Copyright © 2026 AKS ONE CI | Apache License 2.0", font=("Inter", 9), text_color="#666666")
        self.copyright_label.pack(side="bottom", pady=10)

        self.after(200, self.update_progress)

    def update_progress(self):
        val = self.progress.get()
        if val < 1:
            step = 0.05
            new_val = min(1.0, val + step)
            self.progress.set(new_val)

            # Dynamic loading text for AKS ONE CI services
            if new_val < 0.20:
                self.status_label.configure(text="Initialisation de la base de données SQLite...")
            elif new_val < 0.40:
                self.status_label.configure(text="Chargement de la Marketplace d'achats...")
            elif new_val < 0.60:
                self.status_label.configure(text="Synchronisation du réseau d'Artisans...")
            elif new_val < 0.80:
                self.status_label.configure(text="Chargement des annonces de l'Immobilier...")
            else:
                self.status_label.configure(text="Connexion sécurisée en cours...")

            self.after(60, self.update_progress)
        else:
            self.destroy()
            self.on_finish()
