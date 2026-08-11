/*
 * Copyright © 2026 AKS ONE CI
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 * http://www.apache.org/licenses/LICENSE-2.0
 */

import Link from "next/link";

export default function Footer() {
  return (
    <footer className="bg-aks-dark-grey text-white pt-16 pb-8">
      <div className="container mx-auto px-4">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-12 mb-12">
          <div className="space-y-4">
            <h3 className="text-aks-orange">AKS ONE CI</h3>
            <p className="text-gray-400 text-body-secondary leading-relaxed">
              La Super App conçue pour simplifier le quotidien des Ivoiriens.
              Connectez-vous aux professionnels et développez vos opportunités.
            </p>
            <p className="font-display font-medium text-aks-green italic">
              Union, Discipline, Travail
            </p>
          </div>

          <div>
            <h4 className="font-display font-semibold text-lg mb-6">Services</h4>
            <ul className="space-y-3 text-gray-400 text-body-secondary">
              <li><Link href="#" className="hover:text-aks-orange">Marketplace</Link></li>
              <li><Link href="#" className="hover:text-aks-orange">Artisans</Link></li>
              <li><Link href="#" className="hover:text-aks-orange">Immobilier</Link></li>
              <li><Link href="#" className="hover:text-aks-orange">Santé & Éducation</Link></li>
            </ul>
          </div>

          <div>
            <h4 className="font-display font-semibold text-lg mb-6">Entreprise</h4>
            <ul className="space-y-3 text-gray-400 text-body-secondary">
              <li><Link href="#" className="hover:text-aks-orange">À propos</Link></li>
              <li><Link href="#" className="hover:text-aks-orange">Carrières</Link></li>
              <li><Link href="#" className="hover:text-aks-orange">Partenaires</Link></li>
              <li><Link href="#" className="hover:text-aks-orange">Contact</Link></li>
            </ul>
          </div>

          <div>
            <h4 className="font-display font-semibold text-lg mb-6">Légal</h4>
            <ul className="space-y-3 text-gray-400 text-body-secondary">
              <li><Link href="#" className="hover:text-aks-orange">Conditions d'utilisation</Link></li>
              <li><Link href="#" className="hover:text-aks-orange">Politique de confidentialité</Link></li>
              <li><Link href="#" className="hover:text-aks-orange">Mentions légales</Link></li>
            </ul>
          </div>
        </div>

        <div className="border-t border-gray-800 pt-8 flex flex-col md:flex-row justify-between items-center gap-4">
          <p className="text-gray-500 text-body-small">
            Copyright © 2026 AKS ONE CI. Tous droits réservés.
          </p>
          <div className="flex gap-6">
            <span className="text-aks-orange">Facebook</span>
            <span className="text-aks-blue">LinkedIn</span>
            <span className="text-aks-green">WhatsApp</span>
          </div>
        </div>
      </div>
    </footer>
  );
}
