/*
 * Copyright © 2026 AKS ONE CI
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 * http://www.apache.org/licenses/LICENSE-2.0
 */

"use client";

import Image from "next/image";
import { useState } from "react";
import { MaintenanceTool } from "@/components/tools/MaintenanceTool";
import { HardwareTool } from "@/components/tools/HardwareTool";
import { ElectronicTool } from "@/components/tools/ElectronicTool";
import { NetworkTool } from "@/components/tools/NetworkTool";
import { SecurityTool } from "@/components/tools/SecurityTool";
import { AdbTool } from "@/components/tools/AdbTool";

export default function Home() {
  const [activeTool, setActiveTool] = useState<string | null>(null);

  const tools = [
    { name: "Maintenance", color: "bg-aks-red", text: "text-white", component: <MaintenanceTool /> },
    { name: "Hardware", color: "bg-aks-yellow", text: "text-black", component: <HardwareTool /> },
    { name: "Electronic", color: "bg-aks-orange", text: "text-white", component: <ElectronicTool /> },
    { name: "Network", color: "bg-aks-blue", text: "text-white", component: <NetworkTool /> },
    { name: "Security", color: "bg-aks-green", text: "text-white", component: <SecurityTool /> },
    { name: "ADB Tools", color: "bg-aks-white", text: "text-black", component: <AdbTool /> },
  ];

  return (
    <div className="flex h-screen bg-aks-black">
      {/* Sidebar */}
      <aside className="w-64 bg-aks-sidebar flex flex-col items-center py-8">
        <h2 className="text-aks-orange font-display font-bold text-2xl mb-12">
          A.K.S TECH
        </h2>
        <nav className="w-full">
          <ul className="space-y-2 px-4">
            <li
              className={`px-4 py-2 rounded cursor-pointer transition-colors ${!activeTool ? 'bg-aks-orange/20 text-aks-orange' : 'text-gray-400 hover:bg-white/5'}`}
              onClick={() => setActiveTool(null)}
            >
              Dashboard
            </li>
            <li className="px-4 py-2 text-gray-400 hover:bg-white/5 rounded cursor-pointer">
              Settings
            </li>
            <li className="px-4 py-2 text-gray-400 hover:bg-white/5 rounded cursor-pointer">
              About
            </li>
          </ul>
        </nav>
      </aside>

      {/* Main Content */}
      <main className="flex-1 flex flex-col items-center p-8 overflow-y-auto">
        <div className="max-w-4xl w-full text-center">
          {/* Logo and Header */}
          <div className="mb-8 flex flex-col items-center">
            <div className="w-24 h-24 relative mb-4">
              <Image
                src="/logo.png"
                alt="AKS Logo"
                fill
                className="object-contain"
              />
            </div>
            <h1 className="text-aks-orange text-2xl font-display font-bold mb-2">
              A.K.S NEWS TECHNOLOGY ULTIMATE BOX KIT
            </h1>
            <p className="text-aks-white text-md">
              {activeTool ? `Outil: ${activeTool}` : "Bienvenue dans votre kit ultime"}
            </p>
          </div>

          {!activeTool ? (
            <>
              {/* Contact Info */}
              <div className="mb-12 space-y-1">
                <p className="text-aks-green font-medium text-sm">
                  WhatsApp/Tel: +2250101521947
                </p>
                <p className="text-aks-blue font-medium text-sm">
                  Email: aksnewtechnology@gmail.com
                </p>
              </div>

              {/* Tools Grid */}
              <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6">
                {tools.map((tool) => (
                  <button
                    key={tool.name}
                    onClick={() => setActiveTool(tool.name)}
                    className={`${tool.color} ${tool.text} font-bold py-6 px-4 rounded-aks shadow-lg hover:scale-105 transition-transform active:scale-95`}
                  >
                    {tool.name}
                  </button>
                ))}
              </div>
            </>
          ) : (
            <div className="text-left animate-in fade-in slide-in-from-bottom-4 duration-300">
              <button
                onClick={() => setActiveTool(null)}
                className="mb-6 text-gray-400 hover:text-white flex items-center gap-2"
              >
                ← Retour au Dashboard
              </button>
              {tools.find(t => t.name === activeTool)?.component}
            </div>
          )}

          {/* Footer Motto */}
          <footer className="mt-16 text-aks-green font-medium">
            Union • Discipline • Travail
          </footer>
        </div>
      </main>
    </div>
  );
}
