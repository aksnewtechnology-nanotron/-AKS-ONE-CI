# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from PIL import Image
import os
from config import *

class AboutFrame(ctk.CTkFrame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.app_root = app_root

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Main Info Panel
        self.panel = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.panel.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")
        self.panel.grid_columnconfigure(0, weight=1)

        # Big Logo
        try:
            if os.path.exists(LOGO_PATH):
                self.logo_img = ctk.CTkImage(Image.open(LOGO_PATH), size=(160, 160))
                self.logo_label = ctk.CTkLabel(self.panel, image=self.logo_img, text="")
                self.logo_label.pack(pady=(25, 10))
        except Exception as e:
            print(f"Error loading about logo: {e}")

        # Title and Version
        self.title_lbl = ctk.CTkLabel(self.panel, text=APP_NAME, font=("Poppins", 18, "bold"), text_color=ORANGE)
        self.title_lbl.pack(pady=2)

        self.version_lbl = ctk.CTkLabel(self.panel, text=f"Version {VERSION} (Édition Desktop Multiplateforme)", font=("Inter", 11), text_color="#AAAAAA")
        self.version_lbl.pack(pady=(0, 15))

        # National Motto Banner
        self.motto_banner = ctk.CTkFrame(self.panel, fg_color="#2B2B2B", height=45, corner_radius=8)
        self.motto_banner.pack(fill="x", padx=40, pady=5)
        self.motto_banner.pack_propagate(False)

        self.motto_text_lbl = ctk.CTkLabel(self.motto_banner, text=f"Devise de la Côte d'Ivoire : « {MOTTO} »", font=("Poppins", 12, "bold", "italic"), text_color=YELLOW)
        self.motto_text_lbl.pack(expand=True)

        # Description / Mission Statement
        self.desc_box = ctk.CTkTextBox(self.panel, font=("Inter", 12), text_color=WHITE, fg_color="transparent", height=110, wrap="word")
        self.desc_box.pack(fill="x", padx=40, pady=15)

        mission_text = (
            "À propos de AKS ONE CI :\n"
            "AKS ONE CI est la Super App révolutionnaire qui réunit les services essentiels de la Côte d'Ivoire "
            "sur une seule plateforme intégrée : achats, ventes, artisans, entreprises, offres d'emploi, "
            "immobilier, santé, éducation, paiements numériques sécurisés, et bien plus encore.\n\n"
            "Simple, rapide et hautement sécurisée, notre suite logicielle facilite le quotidien de millions "
            "de citoyens tout en dynamisant l'économie locale et en favorisant l'inclusion technologique."
        )
        self.desc_box.insert("1.0", mission_text)
        self.desc_box.configure(state="disabled")

        # Official Contacts Section
        self.contacts_frame = ctk.CTkFrame(self.panel, fg_color="#2B2B2B", corner_radius=10)
        self.contacts_frame.pack(fill="x", padx=40, pady=5)

        ctk.CTkLabel(self.contacts_frame, text="CONTACTS OFFICIELS ET ASSISTANCE", font=("Poppins", 11, "bold"), text_color=GREEN).pack(pady=(10, 5))

        self.phone_lbl = ctk.CTkLabel(self.contacts_frame, text=f"WhatsApp / Téléphone : {PHONE_WHATSAPP}", font=("Inter", 11), text_color=WHITE)
        self.phone_lbl.pack()

        self.email_lbl = ctk.CTkLabel(self.contacts_frame, text=f"E-mail Professionnel : {GMAIL}", font=("Inter", 11), text_color=WHITE)
        self.email_lbl.pack(pady=(0, 10))

        # Licensing / Footer
        self.footer_lbl = ctk.CTkLabel(self.panel, text="Copyright © 2026 AKS ONE CI. Sous Licence Apache 2.0.\nTous Droits Réservés.", font=("Inter", 10), text_color="#666666", justify="center")
        self.footer_lbl.pack(side="bottom", pady=15)
