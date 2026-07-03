/*
 * Copyright © 2026 AKS ONE CI
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 * http://www.apache.org/licenses/LICENSE-2.0
 */

import Header from "@/components/layout/Header";
import Footer from "@/components/layout/Footer";
import Image from "next/image";

export default function Home() {
  return (
    <>
      <Header />

      <main className="flex-1">
        {/* Hero Section */}
        <section className="relative bg-gradient-to-br from-white to-orange-50 py-20 overflow-hidden">
          <div className="container mx-auto px-4 grid grid-cols-1 lg:grid-cols-2 gap-12 items-center">
            <div className="space-y-8 animate-in fade-in slide-in-from-left duration-1000">
              <div className="inline-flex items-center gap-2 px-4 py-2 bg-orange-100 text-aks-orange rounded-full font-medium text-body-small">
                🇨🇮 AKS ONE CI
              </div>
              <h1 className="text-aks-dark-grey leading-tight">
                La Super App qui <span className="text-aks-orange">transforme</span> le quotidien des Ivoiriens.
              </h1>
              <p className="text-lg text-gray-600 max-w-xl">
                Une seule plateforme pour tous vos besoins : achat, vente, services d'artisans, offres d'emploi, et bien plus encore. Connectez-vous au futur numérique de la Côte d'Ivoire.
              </p>
              <div className="flex flex-wrap gap-4">
                <button className="px-8 py-4 bg-aks-orange text-white font-bold text-lg hover:scale-105 shadow-xl shadow-aks-orange/20">
                  Découvrir nos services
                </button>
                <button className="px-8 py-4 border-2 border-aks-green text-aks-green font-bold text-lg hover:bg-aks-green/5">
                  Devenir partenaire
                </button>
              </div>
              <div className="flex items-center gap-4 text-body-secondary font-medium text-aks-green">
                <span>Union</span> • <span>Discipline</span> • <span>Travail</span>
              </div>
            </div>

            <div className="relative flex justify-center lg:justify-end animate-in fade-in zoom-in duration-1000">
              <div className="relative w-[300px] h-[300px] md:w-[450px] md:h-[450px] bg-white rounded-full p-8 shadow-2xl flex items-center justify-center">
                <Image
                  src="/logo.png"
                  alt="AKS ONE CI Official Logo"
                  width={350}
                  height={350}
                  className="object-contain"
                  priority
                />
              </div>
              <div className="absolute top-10 right-10 bg-aks-green text-white p-4 rounded-aks shadow-lg rotate-12">
                🚀 +1000 Artisans
              </div>
              <div className="absolute bottom-10 left-10 bg-aks-blue text-white p-4 rounded-aks shadow-lg -rotate-12">
                💳 Paiement Sécurisé
              </div>
            </div>
          </div>
        </section>

        {/* Services Overview */}
        <section className="py-24 bg-white" id="marketplace">
          <div className="container mx-auto px-4">
            <div className="text-center max-w-3xl mx-auto mb-20 space-y-4">
              <h2 className="text-aks-dark-grey">Tout ce dont vous avez besoin, <span className="text-aks-green">en un clic</span>.</h2>
              <p className="text-gray-500">Explorez nos catégories et trouvez les meilleurs professionnels et opportunités à travers toute la Côte d'Ivoire.</p>
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8">
              {[
                { title: "Marketplace", icon: "🛍️", desc: "Achat et vente de produits locaux et internationaux." },
                { title: "Artisans", icon: "🛠️", desc: "Trouvez des professionnels qualifiés pour vos travaux." },
                { title: "Emplois", icon: "💼", desc: "Découvrez des opportunités de carrière partout au pays." },
                { title: "Immobilier", icon: "🏠", desc: "Louez ou achetez votre futur chez-vous en sécurité." },
              ].map((service, i) => (
                <div key={i} className="card p-8 hover:border-aks-orange border border-transparent transition-all hover:scale-105 group">
                  <div className="text-4xl mb-6">{service.icon}</div>
                  <h3 className="text-xl font-bold mb-4 group-hover:text-aks-orange">{service.title}</h3>
                  <p className="text-gray-500 text-body-secondary">{service.desc}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        {/* Vision Section */}
        <section className="py-24 bg-gray-50 overflow-hidden">
          <div className="container mx-auto px-4 grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
            <div className="relative">
              <div className="aspect-square bg-aks-orange/10 rounded-aks flex items-center justify-center p-12">
                <div className="text-6xl text-aks-orange font-display font-bold">AKS</div>
              </div>
              <div className="absolute inset-0 bg-gradient-to-tr from-aks-orange/20 to-transparent rounded-aks"></div>
            </div>
            <div className="space-y-6">
              <h2 className="text-aks-dark-grey">Notre Vision</h2>
              <p className="text-lg text-gray-600 leading-relaxed">
                AKS ONE CI est né de la volonté de favoriser le développement économique et la transformation numérique de la Côte d'Ivoire. Nous connectons les citoyens, les professionnels et les entreprises sur une plateforme unique et sécurisée.
              </p>
              <ul className="space-y-4">
                {[
                  "Inclusion financière pour tous",
                  "Digitalisation des services de proximité",
                  "Soutien à l'entreprenariat local",
                  "Sécurité et confiance numérique"
                ].map((item, i) => (
                  <li key={i} className="flex items-center gap-3 font-medium">
                    <span className="text-aks-green">✓</span> {item}
                  </li>
                ))}
              </ul>
            </div>
          </div>
        </section>
      </main>

      <Footer />
    </>
  );
}
