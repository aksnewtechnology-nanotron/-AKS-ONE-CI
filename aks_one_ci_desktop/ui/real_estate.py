# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from config import *

class RealEstateFrame(ctk.CTkFrame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.app_root = app_root

        self.grid_columnconfigure((0, 1), weight=1, uniform="equal")
        self.grid_rowconfigure(0, weight=1)

        # Left Column - Property Listings
        self.left_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.left_col.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.left_col.grid_columnconfigure(0, weight=1)
        self.left_col.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(self.left_col, text="PORTAIL DE L'IMMOBILIER SÉCURISÉ", font=("Poppins", 15, "bold"), text_color=BLUE).grid(row=0, column=0, pady=(15, 5), padx=15, sticky="w")

        # Search Box
        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.filter_properties())
        self.search_entry = ctk.CTkEntry(self.left_col, placeholder_text="Filtrer par quartier ou prix (ex: Cocody)...", font=("Inter", 11), textvariable=self.search_var)
        self.search_entry.grid(row=1, column=0, padx=15, pady=5, sticky="ew")

        # Scrollable listings
        self.scroll_frame = ctk.CTkScrollableFrame(self.left_col, fg_color="transparent")
        self.scroll_frame.grid(row=2, column=0, padx=15, pady=(5, 15), sticky="nsew")

        self.properties_data = [
            {"id": "r1", "title": "Appartement Meublé 2 Pièces", "type": "Location", "city": "Abidjan (Cocody, Angré)", "price": "45,000 FCFA / nuit", "desc": "Appartement de standing entièrement climatisé, Wi-Fi haut débit, bouquet Canal+, sécurité 24h/24."},
            {"id": "r2", "title": "Villa Basse 4 Pièces avec Cour", "type": "Vente", "city": "Abidjan (Bingerville)", "price": "65,000,000 FCFA", "desc": "Belle villa neuve, 3 chambres autonomes, grand salon, garage 2 voitures, dans une cité sécurisée."},
            {"id": "r3", "title": "Bureau de Prestige 120m²", "type": "Location", "city": "Abidjan (Plateau)", "price": "850,000 FCFA / mois", "desc": "Espace de bureau idéalement situé au cœur du Plateau, câblage réseau installé, parking privé."}
        ]

        # Right Column - Property Details & Inquiry Form
        self.right_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.right_col.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.right_col.grid_columnconfigure(0, weight=1)
        self.right_col.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self.right_col, text="DÉTAILS ET DEMANDE DE VISITE", font=("Poppins", 14, "bold"), text_color=BLUE).grid(row=0, column=0, pady=(15, 10), padx=15, sticky="w")

        self.detail_frame = ctk.CTkScrollableFrame(self.right_col, fg_color="transparent")
        self.detail_frame.grid(row=1, column=0, padx=15, pady=(5, 15), sticky="nsew")

        self.active_prop = None
        self.prop_widgets = []

        self.render_properties()
        self.show_property_details("r1")

    def render_properties(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        self.prop_widgets = []
        for prop in self.properties_data:
            card = ctk.CTkFrame(self.scroll_frame, fg_color="#2B2B2B", height=80, corner_radius=8)
            card.pack(fill="x", pady=4, padx=5)
            card.pack_propagate(False)

            self.prop_widgets.append((prop, card))

            # Details
            info_f = ctk.CTkFrame(card, fg_color="transparent")
            info_f.pack(side="left", fill="both", expand=True, pady=8)

            ctk.CTkLabel(info_f, text=prop["title"], font=("Poppins", 12, "bold"), text_color=WHITE, anchor="w").pack(fill="x")
            ctk.CTkLabel(info_f, text=f"{prop['type']} • {prop['city']}", font=("Inter", 10), text_color=BLUE, anchor="w").pack(fill="x")
            ctk.CTkLabel(info_f, text=f"Prix : {prop['price']}", font=("Poppins", 10, "bold"), text_color=GREEN, anchor="w").pack(fill="x")

            # Click binding
            card.bind("<Button-1>", lambda event, pid=prop["id"]: self.show_property_details(pid))
            info_f.bind("<Button-1>", lambda event, pid=prop["id"]: self.show_property_details(pid))

    def filter_properties(self):
        query = self.search_var.get().lower()
        for prop, card in self.prop_widgets:
            if query in prop["title"].lower() or query in prop["city"].lower() or query in prop["price"].lower():
                card.pack(fill="x", pady=4, padx=5)
            else:
                card.pack_forget()

    def show_property_details(self, pid):
        self.active_prop = next(p for p in self.properties_data if p["id"] == pid)

        for widget in self.detail_frame.winfo_children():
            widget.destroy()

        prop = self.active_prop

        ctk.CTkLabel(self.detail_frame, text=prop["title"], font=("Poppins", 16, "bold"), text_color=WHITE, anchor="w").pack(fill="x", pady=5)
        ctk.CTkLabel(self.detail_frame, text=f"Type d'offre : {prop['type']}", font=("Inter", 11, "bold"), text_color=BLUE, anchor="w").pack(fill="x")
        ctk.CTkLabel(self.detail_frame, text=f"Localisation : {prop['city']}", font=("Inter", 11), text_color="#AAAAAA", anchor="w").pack(fill="x")
        ctk.CTkLabel(self.detail_frame, text=f"Coût : {prop['price']}", font=("Poppins", 11, "bold"), text_color=GREEN, anchor="w").pack(fill="x", pady=(2, 10))

        # Description
        ctk.CTkLabel(self.detail_frame, text="DESCRIPTION DU BIEN", font=("Poppins", 11, "bold"), text_color="#888888", anchor="w").pack(fill="x", pady=(10, 2))

        desc_text = ctk.CTkTextBox(self.detail_frame, font=("Inter", 11), text_color=WHITE, fg_color=BLACK, height=65)
        desc_text.pack(fill="x", pady=5)
        desc_text.insert("1.0", prop["desc"])
        desc_text.configure(state="disabled")

        # Contact form
        ctk.CTkLabel(self.detail_frame, text="CONTACTER L'AGENT IMMOBILIER", font=("Poppins", 11, "bold"), text_color="#888888", anchor="w").pack(fill="x", pady=(15, 5))

        self.visitor_phone = ctk.CTkEntry(self.detail_frame, placeholder_text="Votre numéro de téléphone pour être rappelé", font=("Inter", 11), height=35)
        self.visitor_phone.pack(fill="x", pady=4)

        # Prefill candidate phone
        user = self.app_root.current_user
        if user:
            self.visitor_phone.insert(0, user["phone"])

        self.visitor_msg = ctk.CTkEntry(self.detail_frame, placeholder_text="Message ou question facultative", font=("Inter", 11), height=35)
        self.visitor_msg.pack(fill="x", pady=4)

        self.inquiry_btn = ctk.CTkButton(self.detail_frame, text="Planifier une Visite Sécurisée", font=("Poppins", 12, "bold"), fg_color=BLUE, hover_color="#0000CC", height=38, command=self.process_inquiry)
        self.inquiry_btn.pack(fill="x", pady=10)

        self.feedback_lbl = ctk.CTkLabel(self.detail_frame, text="", font=("Inter", 11, "bold"), text_color=GREEN, wraplength=300)
        self.feedback_lbl.pack(pady=5)

    def process_inquiry(self):
        phone = self.visitor_phone.get().strip()

        if not phone:
            self.feedback_lbl.configure(text="Erreur : Le numéro de téléphone est requis !", text_color=RED)
            return

        self.feedback_lbl.configure(
            text=f"Votre demande d'intérêt a été envoyée !\nUn agent AKS certifié vous contactera au {phone}.",
            text_color=GREEN
        )
        self.visitor_msg.delete(0, "end")
