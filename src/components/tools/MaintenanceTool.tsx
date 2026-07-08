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

export const MaintenanceTool = () => {
  return (
    <div className="p-6 bg-aks-dark-grey rounded-aks text-white">
      <h3 className="text-aks-red font-bold mb-4">Outils de Maintenance</h3>
      <ul className="space-y-2">
        <li className="p-3 bg-white/5 rounded hover:bg-white/10 cursor-pointer">Nettoyage Système</li>
        <li className="p-3 bg-white/5 rounded hover:bg-white/10 cursor-pointer">Optimisation Disque</li>
        <li className="p-3 bg-white/5 rounded hover:bg-white/10 cursor-pointer">Gestion des Services</li>
      </ul>
    </div>
  );
};
