# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from PIL import Image
import os
import sqlite3
from config import *

class Dashboard(ctk.CTkFrame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.app_root = app_root

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)

        # Header banner card
        self.header_frame = ctk.CTkFrame(self, fg_color="#222222", height=150, corner_radius=12)
        self.header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=10)
        self.header_frame.pack_propagate(False)

        # Logo on left of banner
        try:
            if os.path.exists(LOGO_PATH):
                self.logo_img = ctk.CTkImage(Image.open(LOGO_PATH), size=(110, 110))
                self.logo_label = ctk.CTkLabel(self.header_frame, image=self.logo_img, text="")
                self.logo_label.pack(side="left", padx=20, pady=20)
        except Exception as e:
            print(f"Error loading dashboard logo: {e}")

        # Text on right of banner
        self.header_text_frame = ctk.CTkFrame(self.header_frame, fg_color="transparent")
        self.header_text_frame.pack(side="left", fill="both", expand=True, pady=20)

        self.title_label = ctk.CTkLabel(self.header_text_frame, text=APP_NAME, font=("Poppins", 22, "bold"), text_color=ORANGE, anchor="w")
        self.title_label.pack(fill="x")

        self.motto_label = ctk.CTkLabel(self.header_text_frame, text=f"Devise de la Côte d'Ivoire : « {MOTTO} »", font=("Poppins", 11, "italic"), text_color=YELLOW, anchor="w")
        self.motto_label.pack(fill="x", pady=(2, 0))

        self.desc_label = ctk.CTkLabel(self.header_text_frame, text="La Super App Ivoirienne d'Achats, Ventes, Artisans professionnels, Immobilier, Emplois, et Paiements.", font=("Inter", 11), text_color=WHITE, anchor="w")
        self.desc_label.pack(fill="x", pady=(5, 0))

        # Dynamic Stats Row (User profile summary)
        self.stats_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.stats_frame.grid(row=1, column=0, sticky="ew", padx=10, pady=10)
        self.stats_frame.grid_columnconfigure((0, 1, 2), weight=1)

        # Profile Card
        self.p_card = ctk.CTkFrame(self.stats_frame, fg_color="#2B2B2B", height=120, corner_radius=10)
        self.p_card.grid(row=0, column=0, padx=10, pady=5, sticky="ew")
        self.p_card.grid_propagate(False)
        ctk.CTkLabel(self.p_card, text="MON COMPTE", font=("Poppins", 12, "bold"), text_color=ORANGE).pack(pady=(10, 5))
        self.p_name_lbl = ctk.CTkLabel(self.p_card, text="", font=("Inter", 11), text_color=WHITE)
        self.p_name_lbl.pack()
        self.p_phone_lbl = ctk.CTkLabel(self.p_card, text="", font=("Inter", 11), text_color="#AAAAAA")
        self.p_phone_lbl.pack()

        # Balance Card
        self.b_card = ctk.CTkFrame(self.stats_frame, fg_color="#2B2B2B", height=120, corner_radius=10)
        self.b_card.grid(row=0, column=1, padx=10, pady=5, sticky="ew")
        self.b_card.grid_propagate(False)
        ctk.CTkLabel(self.b_card, text="SOLDE MOBILE MONEY", font=("Poppins", 12, "bold"), text_color=GREEN).pack(pady=(10, 5))
        self.b_val_lbl = ctk.CTkLabel(self.b_card, text="-- FCFA", font=("Poppins", 16, "bold"), text_color=GREEN)
        self.b_val_lbl.pack(pady=5)

        # Support Card
        self.s_card = ctk.CTkFrame(self.stats_frame, fg_color="#2B2B2B", height=120, corner_radius=10)
        self.s_card.grid(row=0, column=2, padx=10, pady=5, sticky="ew")
        self.s_card.grid_propagate(False)
        ctk.CTkLabel(self.s_card, text="SUPPORT TECHNIQUE", font=("Poppins", 12, "bold"), text_color=BLUE).pack(pady=(10, 5))
        ctk.CTkLabel(self.s_card, text=f"WhatsApp/Tél: {PHONE_WHATSAPP}", font=("Inter", 11), text_color=WHITE).pack()
        ctk.CTkLabel(self.s_card, text=f"E-mail: {GMAIL}", font=("Inter", 10), text_color=WHITE).pack()

        # Navigation Shortcuts
        self.shortcut_section = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.shortcut_section.grid(row=2, column=0, sticky="nsew", padx=10, pady=10)
        self.shortcut_section.grid_columnconfigure(0, weight=1)
        self.shortcut_section.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self.shortcut_section, text="EXPLORER LES SERVICES CLÉS D'AKS ONE CI", font=("Poppins", 14, "bold"), text_color=ORANGE).pack(pady=(15, 10))

        self.list_frame = ctk.CTkScrollableFrame(self.shortcut_section, fg_color="transparent")
        self.list_frame.pack(expand=True, fill="both", padx=15, pady=(0, 15))

        # We construct navigation shortcut widgets
        shortcuts_data = [
            ("Marketplace d'Achats", "Achetez du Attiéké, pagnes Baoulé, smartphones importés, café de Côte d'Ivoire à des prix imbattables.", GREEN, "Marketplace (Boutique)"),
            ("Trouver un Artisan", "Accédez à un annuaire certifié de plombiers, électriciens, mécaniciens de confiance près de chez vous.", ORANGE, "Réseau d'Artisans"),
            ("Offres d'Emplois locales", "Postulez à des offres d'emploi exclusives à Abidjan, Bouaké, San Pedro et Yamoussoukro.", YELLOW, "Offres d'Emploi"),
            ("Immobilier & Logement", "Louez des appartements meublés, achetez des villas de standing ou des terrains titrés en toute sécurité.", BLUE, "Immobilier (Logement)"),
            ("Recharge Mobile Money", "Rechargez instantanément votre solde Wave, Orange Money, MTN Moov pour vos transactions.", WHITE, "Portefeuille MM")
        ]

        for title, desc, color, nav_label in shortcuts_data:
            feat_card = ctk.CTkFrame(self.list_frame, fg_color="#2B2B2B", height=75, corner_radius=8)
            feat_card.pack(fill="x", pady=4, padx=5)

            indicator = ctk.CTkFrame(feat_card, width=6, fg_color=color, corner_radius=3)
            indicator.pack(side="left", fill="y", padx=(0, 10))

            txt_f = ctk.CTkFrame(feat_card, fg_color="transparent")
            txt_f.pack(side="left", fill="both", expand=True, pady=10)

            ctk.CTkLabel(txt_f, text=title, font=("Poppins", 12, "bold"), text_color=color, anchor="w").pack(fill="x")
            ctk.CTkLabel(txt_f, text=desc, font=("Inter", 11), text_color="#BBBBBB", anchor="w").pack(fill="x")

            # Deferred class mapping
            btn = ctk.CTkButton(
                feat_card,
                text="Ouvrir",
                font=("Poppins", 11, "bold"),
                fg_color=color,
                text_color=BLACK if color in [YELLOW, WHITE] else WHITE,
                width=80,
                height=30,
                command=lambda nl=nav_label: self.navigate_to(nl)
            )
            btn.pack(side="right", padx=15, pady=20)

    def on_show(self):
        # Refresh wallet and profile info on show
        user = self.app_root.current_user
        if user:
            self.p_name_lbl.configure(text=user["full_name"])
            self.p_phone_lbl.configure(text=f"Tél: {user['phone']}\nRôle: {user['role']}")

            # Fetch fresh wallet balance from SQLite
            try:
                conn = sqlite3.connect(DATABASE_PATH)
                cursor = conn.cursor()
                cursor.execute("SELECT wallet_balance FROM Users WHERE id = ?", (user["id"],))
                row = cursor.fetchone()
                conn.close()
                if row:
                    user["wallet_balance"] = row[0]
            except Exception as e:
                print(f"Error fetching balance: {e}")

            self.b_val_lbl.configure(text=f"{user['wallet_balance']:,} FCFA")

    def navigate_to(self, nav_label):
        # Get frame class mapped to nav_label from main app nav items
        for label, frame_class in self.app_root.nav_items:
            if label == nav_label:
                self.app_root.switch_frame(label, frame_class)
                break
