# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from PIL import Image
import os
import sqlite3
import uuid
from config import *

class ArtisansFrame(ctk.CTkFrame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.app_root = app_root

        self.grid_columnconfigure((0, 1), weight=1, uniform="equal")
        self.grid_rowconfigure(0, weight=1)

        # Left Column - Artisans Browser
        self.left_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.left_col.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.left_col.grid_columnconfigure(0, weight=1)
        self.left_col.grid_rowconfigure(3, weight=1)

        ctk.CTkLabel(self.left_col, text="RÉSEAU D'ARTISANS DE CONFIANCE", font=("Poppins", 15, "bold"), text_color=ORANGE).grid(row=0, column=0, pady=(15, 5), padx=15, sticky="w")

        # Search Entry
        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.filter_artisans())
        self.search_entry = ctk.CTkEntry(self.left_col, placeholder_text="Rechercher par métier ou ville (ex: Abidjan)...", font=("Inter", 11), textvariable=self.search_var)
        self.search_entry.grid(row=1, column=0, padx=15, pady=5, sticky="ew")

        # Smart Home / IoT Promotional banner
        try:
            if os.path.exists(HARDWARE_MODULES_PATH):
                self.banner_img = Image.open(HARDWARE_MODULES_PATH)
                self.ctk_banner = ctk.CTkImage(self.banner_img, size=(320, 120))
                self.banner_lbl = ctk.CTkLabel(self.left_col, image=self.ctk_banner, text="")
                self.banner_lbl.grid(row=2, column=0, padx=15, pady=5)

                # Small tip below banner
                ctk.CTkLabel(self.left_col, text="Promotion: -15% sur les installations électriques IoT", font=("Poppins", 10, "bold"), text_color=YELLOW).grid(row=3, column=0, sticky="w", padx=20)
        except Exception as e:
            print(f"Error loading hardware modules banner in artisans: {e}")

        # Scrollable list
        self.list_scroll = ctk.CTkScrollableFrame(self.left_col, fg_color="transparent")
        self.list_scroll.grid(row=4, column=0, padx=15, pady=(5, 15), sticky="nsew")
        self.left_col.grid_rowconfigure(4, weight=1)

        self.artisans_data = [
            {"id": "a1", "name": "Yao Kouassi", "job": "Électricien Smart Home", "city": "Abidjan (Cocody)", "rating": 4.9, "bio": "Expert certifié en installations électriques, raccordements connectés et domotique locale.", "price": "12,000 FCFA / intervention"},
            {"id": "a2", "name": "Moussa Diakité", "job": "Plombier Sanitaire", "city": "Abidjan (Plateau)", "rating": 4.7, "bio": "Plomberie générale, détection de fuites, dépannages sanitaires urgents 24/7.", "price": "8,500 FCFA / intervention"},
            {"id": "a3", "name": "Ange Gnahoré", "job": "Mécanicien Auto", "city": "Yamoussoukro", "rating": 4.8, "bio": "Réparation de moteurs toutes marques, diagnostic électronique auto embarqué.", "price": "15,000 FCFA / diagnostic"},
            {"id": "a4", "name": "Amadou Coulibaly", "job": "Menuisier & Ébéniste", "city": "Bouaké", "rating": 4.6, "bio": "Conception de meubles en bois massif d'Iroko et Teck, agencement intérieur.", "price": "Sur devis gratuit"}
        ]

        # Right Column - Selected Profile & Booking Form
        self.right_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.right_col.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.right_col.grid_columnconfigure(0, weight=1)
        self.right_col.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self.right_col, text="FICHE ET RESERVATION", font=("Poppins", 14, "bold"), text_color=ORANGE).grid(row=0, column=0, pady=(15, 10), padx=15, sticky="w")

        # Scrollable Details area
        self.detail_scroll = ctk.CTkScrollableFrame(self.right_col, fg_color="transparent")
        self.detail_scroll.grid(row=1, column=0, padx=15, pady=(5, 15), sticky="nsew")

        self.active_artisan = None
        self.artisan_widgets = []

        self.render_artisans()
        self.show_artisan_details("a1")

    def render_artisans(self):
        for widget in self.list_scroll.winfo_children():
            widget.destroy()

        self.artisan_widgets = []
        for art in self.artisans_data:
            card = ctk.CTkFrame(self.list_scroll, fg_color="#2B2B2B", height=75, corner_radius=8)
            card.pack(fill="x", pady=4, padx=5)
            card.pack_propagate(False)

            self.artisan_widgets.append((art, card))

            # Rating on right
            rating_lbl = ctk.CTkLabel(card, text=f"★ {art['rating']}", font=("Poppins", 11, "bold"), text_color=YELLOW)
            rating_lbl.pack(side="right", padx=15)

            # Details
            info_f = ctk.CTkFrame(card, fg_color="transparent")
            info_f.pack(side="left", fill="both", expand=True, pady=8)

            ctk.CTkLabel(info_f, text=art["name"], font=("Poppins", 12, "bold"), text_color=WHITE, anchor="w").pack(fill="x")
            ctk.CTkLabel(info_f, text=f"{art['job']} • {art['city']}", font=("Inter", 10), text_color="#AAAAAA", anchor="w").pack(fill="x")

            # Selection trigger (Bind click on card to show details)
            card.bind("<Button-1>", lambda event, aid=art["id"]: self.show_artisan_details(aid))
            info_f.bind("<Button-1>", lambda event, aid=art["id"]: self.show_artisan_details(aid))

    def filter_artisans(self):
        query = self.search_var.get().lower()
        for art, card in self.artisan_widgets:
            if query in art["name"].lower() or query in art["job"].lower() or query in art["city"].lower():
                card.pack(fill="x", pady=4, padx=5)
            else:
                card.pack_forget()

    def show_artisan_details(self, aid):
        self.active_artisan = next(a for a in self.artisans_data if a["id"] == aid)

        # Clear previous detail widgets
        for widget in self.detail_scroll.winfo_children():
            widget.destroy()

        art = self.active_artisan

        # Title
        ctk.CTkLabel(self.detail_scroll, text=art["name"], font=("Poppins", 16, "bold"), text_color=WHITE, anchor="w").pack(fill="x", pady=5)
        ctk.CTkLabel(self.detail_scroll, text=f"Métier : {art['job']}", font=("Inter", 11, "bold"), text_color=ORANGE, anchor="w").pack(fill="x")
        ctk.CTkLabel(self.detail_scroll, text=f"Zone géographique : {art['city']}", font=("Inter", 11), text_color="#AAAAAA", anchor="w").pack(fill="x")
        ctk.CTkLabel(self.detail_scroll, text=f"Tarif Indicatif : {art['price']}", font=("Poppins", 11, "bold"), text_color=GREEN, anchor="w").pack(fill="x", pady=(2, 10))

        # Bio
        ctk.CTkLabel(self.detail_scroll, text="BIOGRAPHIE & ENGAGEMENT", font=("Poppins", 11, "bold"), text_color="#888888", anchor="w").pack(fill="x", pady=(10, 2))

        bio_text = ctk.CTkTextBox(self.detail_scroll, font=("Inter", 11), text_color=WHITE, fg_color=BLACK, height=65)
        bio_text.pack(fill="x", pady=5)
        bio_text.insert("1.0", art["bio"])
        bio_text.configure(state="disabled")

        # Scheduling form
        ctk.CTkLabel(self.detail_scroll, text="PRENDRE RENDEZ-VOUS EN DIRECT", font=("Poppins", 11, "bold"), text_color="#888888", anchor="w").pack(fill="x", pady=(15, 5))

        self.book_date = ctk.CTkEntry(self.detail_scroll, placeholder_text="Date souhaitée (ex: 15 Juillet 2026)", font=("Inter", 11), height=35)
        self.book_date.pack(fill="x", pady=4)

        self.book_desc = ctk.CTkEntry(self.detail_scroll, placeholder_text="Description de la panne ou du besoin", font=("Inter", 11), height=35)
        self.book_desc.pack(fill="x", pady=4)

        self.book_btn = ctk.CTkButton(self.detail_scroll, text="Réserver l'artisan", font=("Poppins", 12, "bold"), fg_color=ORANGE, hover_color="#CC6A00", height=38, command=self.process_booking)
        self.book_btn.pack(fill="x", pady=10)

        self.feedback_lbl = ctk.CTkLabel(self.detail_scroll, text="", font=("Inter", 11, "bold"), text_color=GREEN, wraplength=300)
        self.feedback_lbl.pack(pady=5)

    def process_booking(self):
        date = self.book_date.get().strip()
        desc = self.book_desc.get().strip()

        if not date or not desc:
            self.feedback_lbl.configure(text="Erreur : Remplissez la date et le descriptif !", text_color=RED)
            return

        self.feedback_lbl.configure(
            text=f"Demande transmise avec succès à {self.active_artisan['name']} !\nIl vous contactera sous peu.",
            text_color=GREEN
        )
        self.book_date.delete(0, "end")
        self.book_desc.delete(0, "end")
