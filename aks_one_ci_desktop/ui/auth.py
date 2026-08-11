# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
import sqlite3
import uuid
import sys
import os

from config import DATABASE_PATH, ORANGE, WHITE, BLACK, GREEN, RED, YELLOW, hash_password

class AuthFrame(ctk.CTkFrame):
    def __init__(self, master, on_login_success, **kwargs):
        super().__init__(master, **kwargs)
        self.on_login_success = on_login_success

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Login/Signup card container
        self.card = ctk.CTkFrame(self, fg_color="#1E1E1E", width=420, height=520, corner_radius=15, border_color="#333333", border_width=1)
        self.card.grid(row=0, column=0, pady=20)
        self.card.pack_propagate(False)

        self.show_login_view()

    def clear_card(self):
        for widget in self.card.winfo_children():
            widget.destroy()

    def show_login_view(self):
        self.clear_card()

        # Header Title
        ctk.CTkLabel(self.card, text="AKS ONE CI", font=("Poppins", 24, "bold"), text_color=ORANGE).pack(pady=(30, 2))
        ctk.CTkLabel(self.card, text="Super App Côte d'Ivoire", font=("Poppins", 12, "italic"), text_color=YELLOW).pack(pady=(0, 20))

        ctk.CTkLabel(self.card, text="CONNEXION SÉCURISÉE", font=("Poppins", 14, "bold"), text_color=WHITE).pack(pady=(0, 15))

        # Email Entry
        self.email_ent = ctk.CTkEntry(self.card, placeholder_text="Adresse E-mail (ex: client@aks.ci)", width=320, font=("Inter", 11), height=38)
        self.email_ent.pack(pady=8)
        self.email_ent.insert(0, "client@aks.ci")

        # Password Entry
        self.pwd_ent = ctk.CTkEntry(self.card, placeholder_text="Mot de passe", show="*", width=320, font=("Inter", 11), height=38)
        self.pwd_ent.pack(pady=8)
        self.pwd_ent.insert(0, "client123")

        # Feedback Label
        self.feedback_lbl = ctk.CTkLabel(self.card, text="", font=("Inter", 11, "bold"), text_color=RED)
        self.feedback_lbl.pack(pady=5)

        # Connect Button
        self.conn_btn = ctk.CTkButton(self.card, text="Se Connecter", font=("Poppins", 12, "bold"), fg_color=ORANGE, hover_color="#CC6A00", width=320, height=40, command=self.process_login)
        self.conn_btn.pack(pady=10)

        # Link to register
        register_link = ctk.CTkButton(self.card, text="Créer un compte gratuit", font=("Inter", 11, "underline"), fg_color="transparent", text_color=WHITE, hover_color="#333333", width=200, height=20, command=self.show_register_view)
        register_link.pack(pady=10)

    def show_register_view(self):
        self.clear_card()

        ctk.CTkLabel(self.card, text="CRÉATION DE COMPTE", font=("Poppins", 16, "bold"), text_color=ORANGE).pack(pady=(20, 15))

        # Full Name Entry
        self.reg_name = ctk.CTkEntry(self.card, placeholder_text="Nom Complet", width=320, font=("Inter", 11), height=32)
        self.reg_name.pack(pady=5)

        # Email Entry
        self.reg_email = ctk.CTkEntry(self.card, placeholder_text="Adresse E-mail", width=320, font=("Inter", 11), height=32)
        self.reg_email.pack(pady=5)

        # Phone Entry
        self.reg_phone = ctk.CTkEntry(self.card, placeholder_text="Numéro WhatsApp/Tél (Paiement)", width=320, font=("Inter", 11), height=32)
        self.reg_phone.pack(pady=5)

        # Role Combobox
        ctk.CTkLabel(self.card, text="Sélectionnez votre type de compte :", font=("Poppins", 10), text_color="#AAAAAA").pack(anchor="w", padx=50, pady=(5, 2))
        self.reg_role = ctk.CTkComboBox(self.card, values=["CLIENT", "ARTISAN", "ENTREPRENEUR"], width=320, font=("Inter", 11), height=32)
        self.reg_role.pack(pady=5)
        self.reg_role.set("CLIENT")

        # Password Entry
        self.reg_pwd = ctk.CTkEntry(self.card, placeholder_text="Mot de passe", show="*", width=320, font=("Inter", 11), height=32)
        self.reg_pwd.pack(pady=5)

        # Feedback Label
        self.feedback_lbl = ctk.CTkLabel(self.card, text="", font=("Inter", 11, "bold"), text_color=RED)
        self.feedback_lbl.pack(pady=2)

        # Register Button
        self.reg_btn = ctk.CTkButton(self.card, text="S'Inscrire Maintenant", font=("Poppins", 12, "bold"), fg_color=ORANGE, hover_color="#CC6A00", width=320, height=38, command=self.process_register)
        self.reg_btn.pack(pady=10)

        # Link to login
        login_link = ctk.CTkButton(self.card, text="Déjà inscrit ? Se connecter", font=("Inter", 11, "underline"), fg_color="transparent", text_color=WHITE, hover_color="#333333", width=200, height=20, command=self.show_login_view)
        login_link.pack(pady=5)

    def process_login(self):
        email = self.email_ent.get().strip()
        pwd = self.pwd_ent.get().strip()

        if not email or not pwd:
            self.feedback_lbl.configure(text="Erreur : Remplissez tous les champs !", text_color=RED)
            return

        try:
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()
            cursor.execute("SELECT id, full_name, email, phone, role, wallet_balance, is_verified FROM Users WHERE email = ? AND password_hash = ?", (email, hash_password(pwd)))
            row = cursor.fetchone()
            conn.close()

            if row:
                user_dict = {
                    "id": row[0],
                    "full_name": row[1],
                    "email": row[2],
                    "phone": row[3],
                    "role": row[4],
                    "wallet_balance": row[5],
                    "is_verified": row[6]
                }
                self.on_login_success(user_dict)
            else:
                self.feedback_lbl.configure(text="Adresse e-mail ou mot de passe incorrect.", text_color=RED)
        except Exception as e:
            self.feedback_lbl.configure(text=f"Erreur de base de données : {e}", text_color=RED)

    def process_register(self):
        name = self.reg_name.get().strip()
        email = self.reg_email.get().strip()
        phone = self.reg_phone.get().strip()
        role = self.reg_role.get()
        pwd = self.reg_pwd.get().strip()

        if not name or not email or not phone or not pwd:
            self.feedback_lbl.configure(text="Erreur : Tous les champs sont requis !", text_color=RED)
            return

        if "@" not in email:
            self.feedback_lbl.configure(text="Erreur : Adresse e-mail invalide !", text_color=RED)
            return

        try:
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            # Generate unique UUID
            user_id = f"usr-{uuid.uuid4().hex[:8]}"

            # Insert user with hashed password
            cursor.execute("""
                INSERT INTO Users (id, full_name, email, phone, password_hash, role)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (user_id, name, email, phone, hash_password(pwd), role))

            # If ARTISAN/ENTREPRENEUR, create a profile too
            if role in ["ARTISAN", "ENTREPRENEUR"]:
                prof_id = f"prof-{uuid.uuid4().hex[:8]}"
                cursor.execute("""
                    INSERT INTO Profiles (id, user_id, bio, category, city, address)
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (prof_id, user_id, f"Profil professionnel de {name}", "Services divers", "Abidjan", "Côte d'Ivoire"))

            conn.commit()
            conn.close()

            # Show login view with success feedback
            self.show_login_view()
            self.feedback_lbl.configure(text="Inscription réussie ! Connectez-vous.", text_color=GREEN)

        except sqlite3.IntegrityError:
            self.feedback_lbl.configure(text="Erreur : Cette adresse e-mail est déjà utilisée.", text_color=RED)
        except Exception as e:
            self.feedback_lbl.configure(text=f"Erreur d'inscription : {e}", text_color=RED)
