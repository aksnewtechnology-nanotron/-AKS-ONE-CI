# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
import sqlite3
import os
from config import *

class MarketplaceFrame(ctk.CTkFrame):
    def __init__(self, master, app_root, **kwargs):
        super().__init__(master, **kwargs)
        self.app_root = app_root

        self.grid_columnconfigure(0, weight=3, uniform="cols")
        self.grid_columnconfigure(1, weight=2, uniform="cols")
        self.grid_rowconfigure(0, weight=1)

        # Left Column - Product Browser
        self.left_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.left_col.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        self.left_col.grid_columnconfigure(0, weight=1)
        self.left_col.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(self.left_col, text="AKS MARKETPLACE", font=("Poppins", 15, "bold"), text_color=GREEN).grid(row=0, column=0, pady=(15, 5), padx=15, sticky="w")

        # Search Box
        self.search_var = ctk.StringVar()
        self.search_var.trace_add("write", lambda *args: self.filter_products())
        self.search_entry = ctk.CTkEntry(self.left_col, placeholder_text="Rechercher un produit...", font=("Inter", 11), textvariable=self.search_var)
        self.search_entry.grid(row=1, column=0, padx=15, pady=5, sticky="ew")

        # Scrollable list
        self.prod_scroll = ctk.CTkScrollableFrame(self.left_col, fg_color="transparent")
        self.prod_scroll.grid(row=2, column=0, padx=15, pady=(5, 15), sticky="nsew")

        # Product Catalogue
        self.products = [
            {"id": "p1", "title": "Attiéké de Grand-Lahou (Sac 5kg)", "desc": "Attiéké frais, grain fin d'excellente qualité supérieure.", "price": 3500.0, "cat": "Alimentation"},
            {"id": "p2", "title": "Pagne Traditionnel Baoulé", "desc": "Pagne tissé main de manière artisanale à Yamoussoukro.", "price": 18500.0, "cat": "Mode"},
            {"id": "p3", "title": "Café Pur Ivoire (Molu 250g)", "desc": "Café Robusta 100% pur de Man, torréfié traditionnellement.", "price": 2200.0, "cat": "Alimentation"},
            {"id": "p4", "title": "Smartphone Android 4G (64GB)", "desc": "Téléphone mobile parfait pour Wave et transferts d'argent.", "price": 45000.0, "cat": "Électronique"},
            {"id": "p5", "title": "Huile de Palme Raffinée (Litre)", "desc": "Huile Dinor locale idéale pour toutes vos cuissons.", "price": 1200.0, "cat": "Alimentation"},
            {"id": "p6", "title": "Chocolat Noir 70% Pur Cacao", "desc": "Chocolat d'origine certifiée Côte d'Ivoire, saveur intense.", "price": 1500.0, "cat": "Alimentation"}
        ]

        # Right Column - Shopping Cart (Panier) & Checkout
        self.right_col = ctk.CTkFrame(self, fg_color="#1E1E1E", corner_radius=12)
        self.right_col.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")
        self.right_col.grid_columnconfigure(0, weight=1)
        self.right_col.grid_rowconfigure(2, weight=1)

        ctk.CTkLabel(self.right_col, text="MON PANIER D'ACHATS", font=("Poppins", 14, "bold"), text_color=ORANGE).grid(row=0, column=0, pady=(15, 10), padx=15, sticky="w")

        self.cart_items = {} # Maps product_id to quantity

        # Scrollable Cart list
        self.cart_scroll = ctk.CTkScrollableFrame(self.right_col, fg_color=BLACK, corner_radius=8, border_color="#333333", border_width=1)
        self.cart_scroll.grid(row=1, column=0, padx=15, pady=5, sticky="nsew")

        # Cart Total and Checkout Box
        self.checkout_box = ctk.CTkFrame(self.right_col, fg_color="transparent")
        self.checkout_box.grid(row=2, column=0, padx=15, pady=15, sticky="ew")
        self.checkout_box.grid_columnconfigure(0, weight=1)

        self.total_lbl = ctk.CTkLabel(self.checkout_box, text="Total: 0 FCFA", font=("Poppins", 15, "bold"), text_color=GREEN, anchor="w")
        self.total_lbl.grid(row=0, column=0, pady=5, sticky="w")

        # Payment Provider Dropdown
        self.provider_combo = ctk.CTkComboBox(self.checkout_box, values=["Wave Côte d'Ivoire", "Orange Money", "MTN Mobile Money", "Moov Money"], font=("Inter", 11), height=35)
        self.provider_combo.grid(row=1, column=0, pady=5, sticky="ew")
        self.provider_combo.set("Wave Côte d'Ivoire")

        self.pay_btn = ctk.CTkButton(self.checkout_box, text="Payer via Mobile Money", font=("Poppins", 12, "bold"), fg_color=ORANGE, hover_color="#CC6A00", height=40, command=self.process_payment)
        self.pay_btn.grid(row=2, column=0, pady=10, sticky="ew")

        # Audit logger
        self.feedback_lbl = ctk.CTkLabel(self.checkout_box, text="", font=("Inter", 11, "bold"), text_color=YELLOW, wraplength=250)
        self.feedback_lbl.grid(row=3, column=0, pady=2, sticky="ew")

        self.product_widgets = []
        self.render_products()
        self.render_cart()

    def render_products(self):
        for widget in self.prod_scroll.winfo_children():
            widget.destroy()

        self.product_widgets = []
        for p in self.products:
            p_card = ctk.CTkFrame(self.prod_scroll, fg_color="#2B2B2B", height=85, corner_radius=8)
            p_card.pack(fill="x", pady=4, padx=5)
            p_card.pack_propagate(False)

            self.product_widgets.append((p, p_card))

            # Left indicator for category
            color = YELLOW if p["cat"] == "Mode" else (BLUE if p["cat"] == "Électronique" else GREEN)
            indicator = ctk.CTkFrame(p_card, width=5, fg_color=color, corner_radius=2)
            indicator.pack(side="left", fill="y", padx=(0, 10))

            # Product details text
            info_f = ctk.CTkFrame(p_card, fg_color="transparent")
            info_f.pack(side="left", fill="both", expand=True, pady=8)

            ctk.CTkLabel(info_f, text=p["title"], font=("Poppins", 12, "bold"), text_color=WHITE, anchor="w").pack(fill="x")
            ctk.CTkLabel(info_f, text=p["desc"], font=("Inter", 10), text_color="#AAAAAA", anchor="w").pack(fill="x")
            ctk.CTkLabel(info_f, text=f"{p['price']:,} FCFA", font=("Poppins", 11, "bold"), text_color=GREEN, anchor="w").pack(fill="x")

            # Add to cart button
            btn = ctk.CTkButton(p_card, text="Ajouter", font=("Poppins", 10, "bold"), fg_color=GREEN, hover_color="#006600", width=65, height=28, command=lambda pid=p["id"]: self.add_to_cart(pid))
            btn.pack(side="right", padx=15, pady=25)

    def filter_products(self):
        query = self.search_var.get().lower()
        for p, card in self.product_widgets:
            if query in p["title"].lower() or query in p["desc"].lower():
                card.pack(fill="x", pady=4, padx=5)
            else:
                card.pack_forget()

    def add_to_cart(self, pid):
        self.cart_items[pid] = self.cart_items.get(pid, 0) + 1
        self.render_cart()
        self.feedback_lbl.configure(text="Produit ajouté au panier !", text_color=GREEN)

    def remove_from_cart(self, pid):
        if pid in self.cart_items:
            if self.cart_items[pid] > 1:
                self.cart_items[pid] -= 1
            else:
                del self.cart_items[pid]
        self.render_cart()

    def render_cart(self):
        for widget in self.cart_scroll.winfo_children():
            widget.destroy()

        total = 0.0

        if not self.cart_items:
            ctk.CTkLabel(self.cart_scroll, text="Votre panier est vide.", font=("Inter", 11, "italic"), text_color="#666666").pack(pady=20)
            self.total_lbl.configure(text="Total: 0 FCFA")
            return

        for pid, qty in self.cart_items.items():
            p = next(prod for prod in self.products if prod["id"] == pid)
            subtotal = p["price"] * qty
            total += subtotal

            cart_row = ctk.CTkFrame(self.cart_scroll, fg_color="#222222", height=45, corner_radius=6)
            cart_row.pack(fill="x", pady=3, padx=5)
            cart_row.pack_propagate(False)

            ctk.CTkLabel(cart_row, text=f"{p['title'][:20]}.. x{qty}", font=("Inter", 11), text_color=WHITE).pack(side="left", padx=10)

            # Action button remove
            rem_btn = ctk.CTkButton(cart_row, text="X", font=("Inter", 9, "bold"), fg_color=RED, hover_color="#CC0000", width=22, height=22, command=lambda p_id=pid: self.remove_from_cart(p_id))
            rem_btn.pack(side="right", padx=10, pady=11)

            ctk.CTkLabel(cart_row, text=f"{subtotal:,} FCFA", font=("Poppins", 10, "bold"), text_color=GREEN).pack(side="right", padx=5)

        self.total_lbl.configure(text=f"Total: {total:,} FCFA")
        self.cart_total = total

    def process_payment(self):
        if not self.cart_items:
            self.feedback_lbl.configure(text="Erreur : Votre panier est vide !", text_color=RED)
            return

        user = self.app_root.current_user
        if not user:
            return

        provider = self.provider_combo.get()
        total = self.cart_total

        try:
            conn = sqlite3.connect(DATABASE_PATH)
            cursor = conn.cursor()

            # Fetch current balance
            cursor.execute("SELECT wallet_balance FROM Users WHERE id = ?", (user["id"],))
            curr_bal = cursor.fetchone()[0]

            if curr_bal < total:
                self.feedback_lbl.configure(text=f"Solde insuffisant ({curr_bal:,} FCFA).\nVeuillez recharger votre portefeuille.", text_color=RED)
                conn.close()
                return

            # Deduct
            new_bal = curr_bal - total
            cursor.execute("UPDATE Users SET wallet_balance = ? WHERE id = ?", (new_bal, user["id"]))
            conn.commit()
            conn.close()

            user["wallet_balance"] = new_bal
            self.feedback_lbl.configure(text=f"Paiement de {total:,} FCFA approuvé via {provider} !\nProduits en cours de livraison.", text_color=GREEN)

            # Reset Cart
            self.cart_items = {}
            self.render_cart()

        except Exception as e:
            self.feedback_lbl.configure(text=f"Erreur de transaction : {e}", text_color=RED)
