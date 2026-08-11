# Copyright © 2026 AKS ONE CI
# Licensed under Apache License 2.0

import os
import sqlite3

# Brand Palette Colors
RED = "#FF0000"
YELLOW = "#FFFF00"
ORANGE = "#FF8C00"
WHITE = "#FFFFFF"
GREEN = "#008000"
BLUE = "#0000FF"
DARK_GREY = "#333333"
BLACK = "#1A1A1A"
SIDEBAR_GREY = "#2B2B2B"

# National Motto (Côte d'Ivoire)
MOTTO = "Union, Discipline, Travail"

# Contact Information
PHONE_WHATSAPP = "+2250101521947"
GMAIL = "aksnewtechnology@gmail.com"

# App Info
APP_NAME = "AKS ONE CI Super App"
VERSION = "1.0.0"

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
LOGO_PATH = os.path.join(ASSETS_DIR, "logo.png")
HARDWARE_MODULES_PATH = os.path.join(ASSETS_DIR, "hardware_modules.jpg")
ICON_PATH = os.path.join(ASSETS_DIR, "icons", "icon.ico")
ICON_PNG_PATH = os.path.join(ASSETS_DIR, "icons", "icon.png")
DATABASE_PATH = os.path.join(BASE_DIR, "database.db")

def hash_password(password):
    import hashlib
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def init_database():
    """Initializes the SQLite database with the tables defined in the schema."""
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()

    # 1. Users Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Users (
            id TEXT PRIMARY KEY,
            full_name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT CHECK(role IN ('CLIENT', 'ARTISAN', 'ENTREPRENEUR', 'ADMIN')) NOT NULL,
            wallet_balance REAL DEFAULT 15000.0,
            is_verified INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    # 2. Profiles Table (Artisans & Entreprises)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Profiles (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL,
            bio TEXT,
            category TEXT,
            city TEXT,
            address TEXT,
            rating REAL DEFAULT 5.0,
            skills TEXT,
            FOREIGN KEY (user_id) REFERENCES Users(id)
        )
    """)

    # 3. Products/Services Table (Items)
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Items (
            id TEXT PRIMARY KEY,
            owner_id TEXT NOT NULL,
            type TEXT CHECK(type IN ('PRODUCT', 'SERVICE')) NOT NULL,
            title TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            status TEXT CHECK(status IN ('AVAILABLE', 'SOLD_OUT', 'INACTIVE')) DEFAULT 'AVAILABLE',
            FOREIGN KEY (owner_id) REFERENCES Profiles(id)
        )
    """)

    # 4. Reviews Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Reviews (
            id TEXT PRIMARY KEY,
            author_id TEXT NOT NULL,
            target_id TEXT NOT NULL,
            rating INTEGER NOT NULL,
            comment TEXT,
            FOREIGN KEY (author_id) REFERENCES Users(id)
        )
    """)

    # Insert mock database data if first time
    cursor.execute("SELECT COUNT(*) FROM Users")
    if cursor.fetchone()[0] == 0:
        # Create default Admin/User
        cursor.execute("""
            INSERT INTO Users (id, full_name, email, phone, password_hash, role, wallet_balance, is_verified)
            VALUES ('usr-admin', 'Administrateur AKS', 'admin@aks.ci', '+2250101521947', ?, 'ADMIN', 150000.0, 1)
        """, (hash_password('admin123'),))
        cursor.execute("""
            INSERT INTO Users (id, full_name, email, phone, password_hash, role, wallet_balance, is_verified)
            VALUES ('usr-client', 'Marc Koffi', 'client@aks.ci', '+2250707070707', ?, 'CLIENT', 25000.0, 1)
        """, (hash_password('client123'),))

    cursor.execute("SELECT COUNT(*) FROM Profiles")
    if cursor.fetchone()[0] == 0:
        # Mock profiles for artisans
        cursor.execute("""
            INSERT INTO Profiles (id, user_id, bio, category, city, address, rating, skills)
            VALUES ('prof-artisan1', 'usr-admin', 'Spécialiste de la plomberie sanitaire et raccordements complexes.', 'Plomberie', 'Abidjan', 'Cocody, Boulevard de France', 4.8, 'Fuites, tuyaux, robinetterie')
        """)

    cursor.execute("SELECT COUNT(*) FROM Items")
    if cursor.fetchone()[0] == 0:
        # Mock items
        cursor.execute("""
            INSERT INTO Items (id, owner_id, type, title, description, price, status)
            VALUES ('item-prod1', 'prof-artisan1', 'PRODUCT', 'Robinet en Laiton Standard', 'Robinet haut de gamme ultra résistant.', 4500.0, 'AVAILABLE')
        """)
        cursor.execute("""
            INSERT INTO Items (id, owner_id, type, title, description, price, status)
            VALUES ('item-serv1', 'prof-artisan1', 'SERVICE', 'Remplacement de joint de robinet', 'Intervention rapide à domicile en moins de 2 heures.', 7500.0, 'AVAILABLE')
        """)

    conn.commit()
    conn.close()
    print("SQLite Database initialized.")
