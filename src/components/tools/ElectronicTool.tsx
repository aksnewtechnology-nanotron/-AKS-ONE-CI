/*
 * Copyright © 2026 AKS ONE CI
 *
 * Licensed under the Apache License, Version 2.0 (the "License");
 * you may not use this file except in compliance with the License.
 * You may obtain a copy of the License at
 *
 * http://www.apache.org/licenses/LICENSE-2.0
 */

import React from 'react';

export const ElectronicTool = () => {
  return (
    <div className="p-6 bg-aks-dark-grey rounded-aks text-white">
      <h3 className="text-aks-orange font-bold mb-4">Outils Électroniques</h3>
      <ul className="space-y-2">
        <li className="p-3 bg-white/5 rounded hover:bg-white/10 cursor-pointer">Calculateur de Résistance</li>
        <li className="p-3 bg-white/5 rounded hover:bg-white/10 cursor-pointer">Schémas de Circuits</li>
        <li className="p-3 bg-white/5 rounded hover:bg-white/10 cursor-pointer">Test de Continuité</li>
      </ul>
    </div>
  );
};
