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

export default function Header() {
  return (
    <header className="sticky top-0 z-50 w-full bg-white/80 backdrop-blur-md border-b border-gray-100">
      <div className="container mx-auto px-4 h-20 flex items-center justify-between">
        <Link href="/" className="flex items-center gap-2">
          <Image
            src="/logo.png"
            alt="AKS ONE CI"
            width={50}
            height={50}
            className="rounded-full"
          />
          <span className="font-display font-bold text-2xl text-aks-orange">
            AKS ONE CI
          </span>
        </Link>

        <nav className="hidden md:flex items-center gap-8">
          <Link href="#marketplace" className="hover:text-aks-orange transition-colors">Marketplace</Link>
          <Link href="#artisans" className="hover:text-aks-orange transition-colors">Artisans</Link>
          <Link href="#emplois" className="hover:text-aks-orange transition-colors">Emplois</Link>
          <Link href="#contact" className="hover:text-aks-orange transition-colors">Contact</Link>
        </nav>

        <div className="flex items-center gap-4">
          <button className="px-6 py-2 border-2 border-aks-orange text-aks-orange hover:bg-aks-orange hover:text-white font-semibold">
            Connexion
          </button>
          <button className="px-6 py-2 bg-aks-green text-white hover:bg-aks-green/90 font-semibold shadow-lg shadow-aks-green/20">
            S'inscrire
          </button>
        </div>
      </div>
    </header>
  );
}
