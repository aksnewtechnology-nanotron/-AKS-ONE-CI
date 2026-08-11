# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from config import *

class JobsFrame(ctk.CTkFrame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.app_root = app_root

        self.grid_columnconfigure((0, 1), weight=1, uniform="equal")
        self.grid_rowconfigure(0, weight=1)

        # Left Column - Job Listings
        self.left_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.left_col.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.left_col.grid_columnconfigure(0, weight=1)
        self.left_col.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(self.left_col, text="OFFRES D'EMPLOI ET OPPORTUNITÉS", font=("Poppins", 15, "bold"), text_color=YELLOW).grid(row=0, column=0, pady=(15, 5), padx=15, sticky="w")

        # Search Box
        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.filter_jobs())
        self.search_entry = ctk.CTkEntry(self.left_col, placeholder_text="Filtrer par poste ou ville...", font=("Inter", 11), textvariable=self.search_var)
        self.search_entry.grid(row=1, column=0, padx=15, pady=5, sticky="ew")

        # Scrollable Listings
        self.scroll_frame = ctk.CTkScrollableFrame(self.left_col, fg_color="transparent")
        self.scroll_frame.grid(row=2, column=0, padx=15, pady=(5, 15), sticky="nsew")

        self.jobs_data = [
            {"id": "j1", "title": "Développeur React Junior", "company": "AKS One Tech", "city": "Abidjan (Plateau)", "salary": "250,000 - 350,000 FCFA", "desc": "Recherche un développeur motivé pour concevoir des modules complémentaires pour notre super-app Next.js."},
            {"id": "j2", "title": "Comptable Agréé Senior", "company": "Cabinet Audit CI", "city": "San Pedro", "salary": "500,000 - 700,000 FCFA", "desc": "Supervision de la comptabilité générale, déclarations fiscales et reporting financier trimestriel."},
            {"id": "j3", "title": "Chauffeur de Livraison Pro", "company": "Distrib Ivoire", "city": "Abidjan (Cocody)", "salary": "120,000 - 150,000 FCFA", "desc": "Livreur avec permis BC de confiance pour livraison rapide de colis de la Marketplace chez les clients."}
        ]

        # Right Column - Application Form & Details
        self.right_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.right_col.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.right_col.grid_columnconfigure(0, weight=1)
        self.right_col.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self.right_col, text="DÉTAILS ET CANDIDATURE", font=("Poppins", 14, "bold"), text_color=YELLOW).grid(row=0, column=0, pady=(15, 10), padx=15, sticky="w")

        self.detail_frame = ctk.CTkScrollableFrame(self.right_col, fg_color="transparent")
        self.detail_frame.grid(row=1, column=0, padx=15, pady=(5, 15), sticky="nsew")

        self.active_job = None
        self.job_widgets = []

        self.render_jobs()
        self.show_job_details("j1")

    def render_jobs(self):
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        self.job_widgets = []
        for job in self.jobs_data:
            card = ctk.CTkFrame(self.scroll_frame, fg_color="#2B2B2B", height=80, corner_radius=8)
            card.pack(fill="x", pady=4, padx=5)
            card.pack_propagate(False)

            self.job_widgets.append((job, card))

            # Details
            info_f = ctk.CTkFrame(card, fg_color="transparent")
            info_f.pack(side="left", fill="both", expand=True, pady=8)

            ctk.CTkLabel(info_f, text=job["title"], font=("Poppins", 12, "bold"), text_color=WHITE, anchor="w").pack(fill="x")
            ctk.CTkLabel(info_f, text=f"{job['company']} • {job['city']}", font=("Inter", 10), text_color=YELLOW, anchor="w").pack(fill="x")
            ctk.CTkLabel(info_f, text=f"Salaire : {job['salary']}", font=("Poppins", 9), text_color=GREEN, anchor="w").pack(fill="x")

            # Click binding
            card.bind("<Button-1>", lambda event, jid=job["id"]: self.show_job_details(jid))
            info_f.bind("<Button-1>", lambda event, jid=job["id"]: self.show_job_details(jid))

    def filter_jobs(self):
        query = self.search_var.get().lower()
        for job, card in self.job_widgets:
            if query in job["title"].lower() or query in job["city"].lower() or query in job["company"].lower():
                card.pack(fill="x", pady=4, padx=5)
            else:
                card.pack_forget()

    def show_job_details(self, jid):
        self.active_job = next(j for j in self.jobs_data if j["id"] == jid)

        for widget in self.detail_frame.winfo_children():
            widget.destroy()

        job = self.active_job

        ctk.CTkLabel(self.detail_frame, text=job["title"], font=("Poppins", 16, "bold"), text_color=WHITE, anchor="w").pack(fill="x", pady=5)
        ctk.CTkLabel(self.detail_frame, text=f"Entreprise : {job['company']}", font=("Inter", 11, "bold"), text_color=YELLOW, anchor="w").pack(fill="x")
        ctk.CTkLabel(self.detail_frame, text=f"Localisation : {job['city']}", font=("Inter", 11), text_color="#AAAAAA", anchor="w").pack(fill="x")
        ctk.CTkLabel(self.detail_frame, text=f"Rémunération : {job['salary']}", font=("Poppins", 11, "bold"), text_color=GREEN, anchor="w").pack(fill="x", pady=(2, 10))

        # Description
        ctk.CTkLabel(self.detail_frame, text="DESCRIPTION DU POSTE", font=("Poppins", 11, "bold"), text_color="#888888", anchor="w").pack(fill="x", pady=(10, 2))

        desc_text = ctk.CTkTextBox(self.detail_frame, font=("Inter", 11), text_color=WHITE, fg_color=BLACK, height=65)
        desc_text.pack(fill="x", pady=5)
        desc_text.insert("1.0", job["desc"])
        desc_text.configure(state="disabled")

        # Application form
        ctk.CTkLabel(self.detail_frame, text="FORMULAIRE DE CANDIDATURE", font=("Poppins", 11, "bold"), text_color="#888888", anchor="w").pack(fill="x", pady=(15, 5))

        self.apply_name = ctk.CTkEntry(self.detail_frame, placeholder_text="Votre nom complet", font=("Inter", 11), height=35)
        self.apply_name.pack(fill="x", pady=4)

        # Prefill candidate name
        user = self.app_root.current_user
        if user:
            self.apply_name.insert(0, user["full_name"])

        self.apply_cover = ctk.CTkEntry(self.detail_frame, placeholder_text="Lettre de motivation courte (Optionnel)", font=("Inter", 11), height=35)
        self.apply_cover.pack(fill="x", pady=4)

        self.apply_btn = ctk.CTkButton(self.detail_frame, text="Soumettre ma Candidature", font=("Poppins", 12, "bold"), fg_color=YELLOW, text_color=BLACK, hover_color="#CCCC00", height=38, command=self.process_application)
        self.apply_btn.pack(fill="x", pady=10)

        self.feedback_lbl = ctk.CTkLabel(self.detail_frame, text="", font=("Inter", 11, "bold"), text_color=GREEN, wraplength=300)
        self.feedback_lbl.pack(pady=5)

    def process_application(self):
        cand_name = self.apply_name.get().strip()

        if not cand_name:
            self.feedback_lbl.configure(text="Erreur : Veuillez saisir votre nom complet !", text_color=RED)
            return

        self.feedback_lbl.configure(
            text=f"Félicitations {cand_name} !\nVotre candidature a été transmise à {self.active_job['company']}.",
            text_color=GREEN
        )
        self.apply_cover.delete(0, "end")
