# AKS ONE CI - Schéma de la Base de Données (MVP V1)

Ce document décrit l'architecture de la base de données pour la version initiale de l'application.

## 1. Utilisateurs (`Users`)
- `id` (UUID): Identifiant unique.
- `full_name` (String): Nom complet.
- `email` (String): Email unique.
- `phone` (String): Numéro de téléphone (Mobile Money).
- `password_hash` (String): Mot de passe chiffré.
- `role` (Enum): `CLIENT`, `ARTISAN`, `ENTREPRENEUR`, `ADMIN`.
- `is_verified` (Boolean): Statut de vérification.
- `avatar_url` (String): Lien vers la photo de profil.
- `created_at` (DateTime): Date d'inscription.

## 2. Artisans & Entreprises (`Profiles`)
- `id` (UUID): Identifiant unique.
- `user_id` (FK): Référence à l'utilisateur.
- `bio` (Text): Description des services.
- `category_id` (FK): Secteur d'activité.
- `city` (String): Ville d'exercice.
- `address` (String): Adresse physique.
- `rating` (Float): Note moyenne.
- `skills` (Array): Liste des compétences.

## 3. Catégories (`Categories`)
- `id` (UUID): Identifiant unique.
- `name` (String): Nom (ex: Plomberie, Électricité, Vente).
- `icon` (String): Nom de l'icône.

## 4. Produits & Services (`Items`)
- `id` (UUID): Identifiant unique.
- `owner_id` (FK): Référence au profil.
- `type` (Enum): `PRODUCT`, `SERVICE`.
- `title` (String): Nom du produit/service.
- `description` (Text): Détails.
- `price` (Decimal): Prix.
- `image_urls` (Array): Galerie d'images.
- `status` (Enum): `AVAILABLE`, `SOLD_OUT`, `INACTIVE`.

## 5. Messagerie (`Messages`)
- `id` (UUID): Identifiant unique.
- `sender_id` (FK): Expéditeur.
- `receiver_id` (FK): Destinataire.
- `content` (Text): Contenu du message.
- `is_read` (Boolean): Statut de lecture.
- `sent_at` (DateTime): Horodatage.

## 6. Avis (`Reviews`)
- `id` (UUID): Identifiant unique.
- `author_id` (FK): Client ayant laissé l'avis.
- `target_id` (FK): Artisan/Produit concerné.
- `rating` (Integer): Note de 1 à 5.
- `comment` (Text): Commentaire.

## Prochaines étapes (Phase 7 & 8)
- Intégration de la table `Payments` (Mobile Money transactions).
- Intégration de la table `Locations` (Coordonnées GPS).
