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

export default function LoginPage() {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center p-4">
      <div className="max-w-md w-full bg-white rounded-aks shadow-xl p-8 space-y-8 border border-gray-100">
        <div className="text-center">
          <Link href="/" className="inline-block">
            <Image src="/logo.png" alt="AKS ONE CI" width={80} height={80} className="mx-auto" />
          </Link>
          <h2 className="mt-6 text-3xl font-display font-bold text-aks-dark-grey">Connexion</h2>
          <p className="mt-2 text-gray-500">Heureux de vous revoir sur AKS ONE CI</p>
        </div>

        <form className="space-y-6">
          <div className="space-y-2">
            <label className="text-sm font-medium text-gray-700">Email ou Numéro de téléphone</label>
            <input
              type="text"
              className="w-full px-4 py-3 rounded-aks border border-gray-200 focus:ring-2 focus:ring-aks-orange focus:border-transparent outline-none transition-all"
              placeholder="votre@email.com"
            />
          </div>
          <div className="space-y-2">
            <div className="flex justify-between">
              <label className="text-sm font-medium text-gray-700">Mot de passe</label>
              <Link href="#" className="text-sm text-aks-orange hover:underline">Oublié ?</Link>
            </div>
            <input
              type="password"
              className="w-full px-4 py-3 rounded-aks border border-gray-200 focus:ring-2 focus:ring-aks-orange focus:border-transparent outline-none transition-all"
              placeholder="••••••••"
            />
          </div>

          <button type="submit" className="w-full py-4 bg-aks-orange text-white font-bold rounded-aks hover:bg-aks-orange/90 transition-all shadow-lg shadow-aks-orange/20">
            Se connecter
          </button>
        </form>

        <p className="text-center text-gray-500 text-sm">
          Vous n'avez pas de compte ?{" "}
          <Link href="/auth/signup" className="text-aks-green font-bold hover:underline">
            S'inscrire gratuitement
          </Link>
        </p>
      </div>
    </div>
  );
}
