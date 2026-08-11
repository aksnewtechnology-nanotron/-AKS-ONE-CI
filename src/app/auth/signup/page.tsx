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
import Image from "next/image";

export default function SignupPage() {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-4">
      <div className="max-w-xl w-full bg-white rounded-aks shadow-xl p-8 space-y-8 border border-gray-100">
        <div className="text-center">
          <Link href="/" className="inline-block">
            <Image src="/logo.png" alt="AKS ONE CI" width={60} height={60} className="mx-auto" />
          </Link>
          <h2 className="mt-6 text-3xl font-display font-bold text-aks-dark-grey">Rejoindre AKS ONE CI</h2>
          <p className="mt-2 text-gray-500">Créez votre compte en quelques secondes</p>
        </div>

        <form className="space-y-6">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <div className="space-y-2">
              <label className="text-sm font-medium text-gray-700">Nom Complet</label>
              <input
                type="text"
                className="w-full px-4 py-3 rounded-aks border border-gray-200 focus:ring-2 focus:ring-aks-green focus:border-transparent outline-none transition-all"
                placeholder="Ex: Jean Kouadio"
              />
            </div>
            <div className="space-y-2">
              <label className="text-sm font-medium text-gray-700">Téléphone (WhatsApp/Paiement)</label>
              <input
                type="tel"
                className="w-full px-4 py-3 rounded-aks border border-gray-200 focus:ring-2 focus:ring-aks-green focus:border-transparent outline-none transition-all"
                placeholder="+225 07..."
              />
            </div>
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium text-gray-700">Email</label>
            <input
              type="email"
              className="w-full px-4 py-3 rounded-aks border border-gray-200 focus:ring-2 focus:ring-aks-green focus:border-transparent outline-none transition-all"
              placeholder="jean@exemple.ci"
            />
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium text-gray-700">Mot de passe</label>
            <input
              type="password"
              className="w-full px-4 py-3 rounded-aks border border-gray-200 focus:ring-2 focus:ring-aks-green focus:border-transparent outline-none transition-all"
              placeholder="••••••••"
            />
          </div>

          <div className="p-4 bg-orange-50 rounded-aks border border-orange-100">
            <p className="text-xs text-orange-800 leading-relaxed">
              En vous inscrivant, vous acceptez les conditions d'utilisation et la politique de confidentialité de AKS ONE CI.
            </p>
          </div>

          <button type="submit" className="w-full py-4 bg-aks-green text-white font-bold rounded-aks hover:bg-aks-green/90 transition-all shadow-lg shadow-aks-green/20">
            Créer mon compte
          </button>
        </form>

        <p className="text-center text-gray-500 text-sm">
          Déjà un compte ?{" "}
          <Link href="/auth/login" className="text-aks-orange font-bold hover:underline">
            Se connecter
          </Link>
        </p>
      </div>
    </div>
  );
}
