# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from PIL import Image
import os
from config import *

class Dashboard(ctk.CTkFrame):
    def __init__(self, master, **kwargs):
        super().__init__(master, **kwargs)

        self.grid_columnconfigure(0, weight=1)

        # Logo and Title
        try:
            self.logo_image = ctk.CTkImage(Image.open(LOGO_PATH), size=(100, 100))
            self.logo_label = ctk.CTkLabel(self, image=self.logo_image, text="")
            self.logo_label.grid(row=0, column=0, pady=20)
        except:
            pass

        self.title_label = ctk.CTkLabel(self, text=APP_NAME, font=("Poppins", 24, "bold"), text_color=ORANGE)
        self.title_label.grid(row=1, column=0, pady=10)

        # Welcome Text
        self.welcome_label = ctk.CTkLabel(self, text="Bienvenue dans votre kit ultime", font=("Inter", 16), text_color=WHITE)
        self.welcome_label.grid(row=2, column=0, pady=5)

        # Contact Info
        self.contact_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.contact_frame.grid(row=3, column=0, pady=20)

        self.phone_label = ctk.CTkLabel(self.contact_frame, text=f"WhatsApp/Tel: {PHONE_WHATSAPP}", font=("Inter", 12), text_color=GREEN)
        self.phone_label.pack()

        self.email_label = ctk.CTkLabel(self.contact_frame, text=f"Email: {GMAIL}", font=("Inter", 12), text_color=BLUE)
        self.email_label.pack()

        # Grid of features (Boilerplate)
        self.features_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.features_frame.grid(row=4, column=0, pady=20, sticky="nsew")
        self.features_frame.grid_columnconfigure((0, 1, 2), weight=1)

        features = [
            ("Maintenance", RED), ("Hardware", YELLOW), ("Electronic", ORANGE),
            ("Network", BLUE), ("Security", GREEN), ("ADB Tools", WHITE)
        ]

        for i, (name, color) in enumerate(features):
            btn = ctk.CTkButton(self.features_frame, text=name, fg_color=color, text_color="#000000" if color in [YELLOW, WHITE] else WHITE)
            btn.grid(row=i//3, column=i%3, padx=10, pady=10)
