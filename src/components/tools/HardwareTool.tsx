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

export const HardwareTool = () => {
  return (
    <div className="p-6 bg-aks-dark-grey rounded-aks text-white">
      <h3 className="text-aks-yellow font-bold mb-4">Diagnostic Hardware</h3>
      <ul className="space-y-2">
        <li className="p-3 bg-white/5 rounded hover:bg-white/10 cursor-pointer">Infos CPU/GPU</li>
        <li className="p-3 bg-white/5 rounded hover:bg-white/10 cursor-pointer">Test Mémoire RAM</li>
        <li className="p-3 bg-white/5 rounded hover:bg-white/10 cursor-pointer">État du Stockage</li>
      </ul>
    </div>
  );
};
