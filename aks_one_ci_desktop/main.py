# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import customtkinter as ctk
from PIL import Image
import os
import sys

# Append parent dir and local dir to sys path for relative imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import *
from launcher import Launcher

# Deferred imports to avoid circular dependency
import ui.auth as auth
import ui.dashboard as db
import ui.marketplace as market
import ui.artisans as arts
import ui.jobs as jobs
import ui.real_estate as re
import ui.wallet as wallet
import ui.about as ab

class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Ensure DB is created
        init_database()

        self.title(APP_NAME)
        self.geometry("1200x800")
        self.minsize(1100, 750)

        # Center on screen
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (1200 // 2)
        y = (screen_height // 2) - (800 // 2)
        self.geometry(f"+{x}+{y}")

        # Set window icon (cross-platform)
        try:
            if os.path.exists(ICON_PNG_PATH):
                self.icon_img = Image.open(ICON_PNG_PATH)
                photo = ctk.CTkImage(self.icon_img, size=(32, 32))
                self.iconphoto(True, photo._light_image)
            elif os.path.exists(ICON_PATH):
                self.iconbitmap(ICON_PATH)
        except Exception as e:
            print(f"Could not load window icon: {e}")

        # UI Colors
        self.configure(fg_color=BLACK)

        # App session data
        self.current_user = None  # Stores dictionary of logged in user: id, name, email, phone, role, wallet_balance

        # Sidebar Shell
        self.sidebar = ctk.CTkFrame(self, width=240, corner_radius=0, fg_color=SIDEBAR_GREY)
        self.sidebar.pack_propagate(False)

        # Content Frame Shell
        self.content = ctk.CTkFrame(self, fg_color="transparent")
        self.content.pack(side="right", expand=True, fill="both", padx=20, pady=20)

        self.frames = {}
        self.sidebar_buttons = {}

        # Default start screen is Auth
        self.show_auth_screen()

    def show_auth_screen(self):
        # Clean up any widgets
        for widget in self.content.winfo_children():
            widget.pack_forget()
        self.sidebar.pack_forget()

        # Load Auth View
        self.auth_frame = auth.AuthFrame(self.content, self.on_login_success, fg_color="transparent")
        self.auth_frame.pack(expand=True, fill="both")

    def on_login_success(self, user_dict):
        self.current_user = user_dict
        self.auth_frame.pack_forget()

        # Build Sidebar and show main UI
        self.build_sidebar()
        self.sidebar.pack(side="left", fill="y")

        # Go to default Dashboard
        self.switch_frame("Tableau de bord", db.Dashboard)

    def logout(self):
        self.current_user = None
        self.frames = {}
        self.show_auth_screen()

    def build_sidebar(self):
        # Clear sidebar children
        for widget in self.sidebar.winfo_children():
            widget.destroy()

        # Logo/Branding
        try:
            if os.path.exists(LOGO_PATH):
                self.side_logo_img = ctk.CTkImage(Image.open(LOGO_PATH), size=(80, 80))
                self.side_logo_label = ctk.CTkLabel(self.sidebar, image=self.side_logo_img, text="")
                self.side_logo_label.pack(pady=(20, 5))
        except Exception as e:
            print(f"Could not load side logo: {e}")

        self.logo_label = ctk.CTkLabel(self.sidebar, text="AKS ONE CI", font=("Poppins", 18, "bold"), text_color=ORANGE)
        self.logo_label.pack(pady=(0, 2))

        self.motto_label = ctk.CTkLabel(self.sidebar, text=MOTTO, font=("Poppins", 9, "italic"), text_color=YELLOW)
        self.motto_label.pack(pady=(0, 15))

        # Profile Card
        self.profile_card = ctk.CTkFrame(self.sidebar, fg_color="#1A1A1A", corner_radius=10, height=80)
        self.profile_card.pack(fill="x", padx=15, pady=(0, 20))
        self.profile_card.pack_propagate(False)

        user_name = self.current_user["full_name"]
        if len(user_name) > 18:
            user_name = user_name[:16] + ".."

        user_role = self.current_user["role"]
        ctk.CTkLabel(self.profile_card, text=user_name, font=("Poppins", 11, "bold"), text_color=WHITE, anchor="w").pack(fill="x", padx=10, pady=(10, 2))
        ctk.CTkLabel(self.profile_card, text=f"Rôle : {user_role}", font=("Inter", 10), text_color=GREEN, anchor="w").pack(fill="x", padx=10)

        # Navigation Items
        self.nav_items = [
            ("Tableau de bord", db.Dashboard),
            ("Portefeuille MM", wallet.WalletFrame),
            ("Marketplace (Boutique)", market.MarketplaceFrame),
            ("Réseau d'Artisans", arts.ArtisansFrame),
            ("Offres d'Emploi", jobs.JobsFrame),
            ("Immobilier (Logement)", re.RealEstateFrame),
            ("À Propos / Support", ab.AboutFrame)
        ]

        self.sidebar_buttons = {}
        for label, frame_class in self.nav_items:
            btn = ctk.CTkButton(
                self.sidebar,
                text=label,
                font=("Poppins", 12, "medium"),
                height=38,
                corner_radius=8,
                fg_color="transparent",
                text_color=WHITE,
                anchor="w",
                hover_color="#3A3A3A",
                command=lambda l=label, f=frame_class: self.switch_frame(l, f)
            )
            btn.pack(fill="x", padx=15, pady=3)
            self.sidebar_buttons[label] = btn

        # Logout button at the very bottom
        logout_btn = ctk.CTkButton(
            self.sidebar,
            text="Déconnexion",
            font=("Poppins", 11, "bold"),
            fg_color="#CC0000",
            text_color=WHITE,
            height=32,
            corner_radius=8,
            hover_color="#990000",
            command=self.logout
        )
        logout_btn.pack(fill="x", side="bottom", padx=15, pady=20)

    def switch_frame(self, label, frame_class):
        # Update button colors for selected state
        for btn_label, btn in self.sidebar_buttons.items():
            if btn_label == label:
                btn.configure(fg_color="#3A3A3A", text_color=ORANGE)
            else:
                btn.configure(fg_color="transparent", text_color=WHITE)

        # Clear active content widgets
        for widget in self.content.winfo_children():
            widget.pack_forget()

        # Instantiate or retrieve frame
        if frame_class not in self.frames:
            self.frames[frame_class] = frame_class(self.content, self, fg_color="transparent")

        # Show frame
        self.frames[frame_class].pack(expand=True, fill="both")

        # Trigger dynamic state reload/refresh on view active
        if hasattr(self.frames[frame_class], "on_show"):
            self.frames[frame_class].on_show()

def start_app():
    app = MainApp()
    app.mainloop()

if __name__ == "__main__":
    launcher = Launcher(on_finish=start_app)
    launcher.mainloop()
