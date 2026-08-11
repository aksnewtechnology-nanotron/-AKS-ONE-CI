# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
import sqlite3
import os
from config import *

class WalletFrame(ctk.CTkFrame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.app_root = app_root

        self.grid_columnconfigure((0, 1), weight=1, uniform="equal")
        self.grid_rowconfigure(0, weight=1)

        # Left Column - Current Balance & Deposit
        self.left_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.left_col.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.left_col.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(self.left_col, text="PORTEFEUILLE MOBILE MONEY", font=("Poppins", 16, "bold"), text_color=GREEN).grid(row=0, column=0, pady=(15, 5), padx=15, sticky="w")
        ctk.CTkLabel(self.left_col, text="Déposez ou retirez des fonds virtuels instantanément.", font=("Inter", 11), text_color="#BBBBBB").grid(row=1, column=0, padx=15, pady=(0, 15), sticky="w")

        # Balance Card Wrapper
        self.bal_card = ctk.CTkFrame(self.left_col, fg_color=BLACK, height=100, corner_radius=10, border_color="#333333", border_width=1)
        self.bal_card.grid(row=2, column=0, padx=15, pady=5, sticky="ew")
        self.bal_card.pack_propagate(False)

        ctk.CTkLabel(self.bal_card, text="SOLDE DISPONIBLE", font=("Poppins", 11, "bold"), text_color="#888888").pack(pady=(12, 2))
        self.bal_val_lbl = ctk.CTkLabel(self.bal_card, text="-- FCFA", font=("Poppins", 20, "bold"), text_color=GREEN)
        self.bal_val_lbl.pack()

        # Deposit Section
        self.dep_frame = ctk.CTkFrame(self.left_col, fg_color="transparent")
        self.dep_frame.grid(row=3, column=0, padx=15, pady=15, sticky="ew")
        self.dep_frame.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(self.dep_frame, text="RECHARGE (DÉPÔT)", font=("Poppins", 12, "bold"), text_color=GREEN).grid(row=0, column=0, pady=(5, 5), sticky="w")

        self.dep_amount = ctk.CTkEntry(self.dep_frame, placeholder_text="Montant en FCFA (ex: 5000)", font=("Inter", 11), height=35)
        self.dep_amount.grid(row=1, column=0, pady=5, sticky="ew")

        # Provider Selector
        self.dep_provider = ctk.CTkComboBox(self.dep_frame, values=["Wave Côte d'Ivoire", "Orange Money", "MTN Mobile Money", "Moov Money"], font=("Inter", 11), height=35)
        self.dep_provider.grid(row=2, column=0, pady=5, sticky="ew")
        self.dep_provider.set("Wave Côte d'Ivoire")

        self.dep_btn = ctk.CTkButton(self.dep_frame, text="Recharger le Solde", font=("Poppins", 12, "bold"), fg_color=GREEN, hover_color="#006600", height=38, command=self.process_deposit)
        self.dep_btn.grid(row=3, column=0, pady=10, sticky="ew")

        # Right Column - Withdrawal & History
        self.right_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.right_col.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.right_col.grid_columnconfigure(0, weight=1)
        self.right_col.grid_rowconfigure(3, weight=1)

        ctk.CTkLabel(self.right_col, text="RETRAIT MOBILE MONEY", font=("Poppins", 15, "bold"), text_color=ORANGE).grid(row=0, column=0, pady=(15, 10), padx=15, sticky="w")

        # Withdraw Section Form
        self.wit_frame = ctk.CTkFrame(self.right_col, fg_color="transparent")
        self.wit_frame.grid(row=1, column=0, padx=15, pady=5, sticky="ew")
        self.wit_frame.grid_columnconfigure(0, weight=1)

        self.wit_amount = ctk.CTkEntry(self.wit_frame, placeholder_text="Montant de retrait en FCFA", font=("Inter", 11), height=35)
        self.wit_amount.grid(row=0, column=0, pady=5, sticky="ew")

        self.wit_provider = ctk.CTkComboBox(self.wit_frame, values=["Wave Côte d'Ivoire", "Orange Money", "MTN Mobile Money", "Moov Money"], font=("Inter", 11), height=35)
        self.wit_provider.grid(row=1, column=0, pady=5, sticky="ew")
        self.wit_provider.set("Wave Côte d'Ivoire")

        self.wit_btn = ctk.CTkButton(self.wit_frame, text="Demander le Retrait", font=("Poppins", 12, "bold"), fg_color=ORANGE, hover_color="#CC6A00", height=38, command=self.process_withdrawal)
        self.wit_btn.grid(row=2, column=0, pady=10, sticky="ew")

        # Log Terminal Output
        self.log_card = ctk.CTkFrame(self.right_col, fg_color=BLACK, corner_radius=10, border_color="#333333", border_width=1)
        self.log_card.grid(row=3, column=0, padx=15, pady=(10, 15), sticky="nsew")
        self.log_card.grid_columnconfigure(0, weight=1)
        self.log_card.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self.log_card, text="AUDIT DES TRANSACTIONS DIRECTES", font=("Poppins", 10, "bold"), text_color="#888888").grid(row=0, column=0, padx=10, pady=(5, 0), sticky="w")
        self.console = ctk.CTkTextBox(self.log_card, font=("Courier New", 11), text_color=GREEN, fg_color="transparent")
        self.console.grid(row=1, column=0, padx=10, pady=5, sticky="nsew")
        self.console.insert("1.0", "=== Portefeuille électronique connecté ===\nFaites un dépôt ou un retrait pour tester les services.\n")
        self.console.configure(state="disabled")

        self.on_show()

    def log(self, message, color=GREEN):
        self.console.configure(state="normal")
        self.console.insert("end", f"\n{message}")
        self.console.see("end")
        self.console.configure(state="disabled")

    def on_show(self):
        user = self.app_root.current_user
        if user:
            # Fetch fresh wallet balance from DB
            try:
                conn = sqlite3.connect(DATABASE_PATH)
                cursor = conn.cursor()
                cursor.execute("SELECT wallet_balance FROM Users WHERE id = ?", (user["id"],))
                row = cursor.fetchone()
                conn.close()
                if row:
                    user["wallet_balance"] = row[0]
            except Exception as e:
                print(f"Error fetching balance in wallet: {e}")

            self.bal_val_lbl.configure(text=f"{user['wallet_balance']:,} FCFA")

    def process_deposit(self):
        amount_str = self.dep_amount.get().strip()
        provider = self.dep_provider.get()

        if not amount_str:
            self.log("[ERREUR] Veuillez entrer un montant de dépôt.", RED)
            return

        try:
            amount = float(amount_str)
            if amount <= 0:
                raise ValueError()
        except ValueError:
            self.log("[ERREUR] Montant de dépôt invalide.", RED)
            return

        user = self.app_root.current_user
        if not user:
            return

        try:
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            # Fetch balance
            cursor.execute("SELECT wallet_balance FROM Users WHERE id = ?", (user["id"],))
            curr_bal = cursor.fetchone()[0]
            new_bal = curr_bal + amount

            # Update DB
            cursor.execute("UPDATE Users SET wallet_balance = ? WHERE id = ?", (new_bal, user["id"]))
            conn.commit()
            conn.close()

            user["wallet_balance"] = new_bal
            self.bal_val_lbl.configure(text=f"{new_bal:,} FCFA")
            self.dep_amount.delete(0, "end")

            self.log(f"[SUCCÈS] Dépôt de {amount:,} FCFA via {provider} effectué avec succès !")
            self.log(f"-> Nouveau solde : {new_bal:,} FCFA")

        except Exception as e:
            self.log(f"[ERREUR] Échec de la transaction : {e}", RED)

    def process_withdrawal(self):
        amount_str = self.wit_amount.get().strip()
        provider = self.wit_provider.get()

        if not amount_str:
            self.log("[ERREUR] Veuillez entrer un montant de retrait.", RED)
            return

        try:
            amount = float(amount_str)
            if amount <= 0:
                raise ValueError()
        except ValueError:
            self.log("[ERREUR] Montant de retrait invalide.", RED)
            return

        user = self.app_root.current_user
        if not user:
            return

        try:
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            # Fetch balance
            cursor.execute("SELECT wallet_balance FROM Users WHERE id = ?", (user["id"],))
            curr_bal = cursor.fetchone()[0]

            if curr_bal < amount:
                self.log(f"[ERREUR] Solde insuffisant ({curr_bal:,} FCFA) pour retirer {amount:,} FCFA.", RED)
                conn.close()
                return

            new_bal = curr_bal - amount

            # Update DB
            cursor.execute("UPDATE Users SET wallet_balance = ? WHERE id = ?", (new_bal, user["id"]))
            conn.commit()
            conn.close()

            user["wallet_balance"] = new_bal
            self.bal_val_lbl.configure(text=f"{new_bal:,} FCFA")
            self.wit_amount.delete(0, "end")

            self.log(f"[SUCCÈS] Retrait de {amount:,} FCFA via {provider} effectué avec succès !")
            self.log(f"-> Nouveau solde : {new_bal:,} FCFA")

        except Exception as e:
            self.log(f"[ERREUR] Échec du retrait : {e}", RED)
