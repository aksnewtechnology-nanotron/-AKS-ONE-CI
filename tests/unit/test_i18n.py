# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
import unittest
from app.presentation.i18n.translator import Translator, _

class TestI18n(unittest.TestCase):
    def test_translations_loading_and_fallback(self):
        # Default french
        Translator.set_language("fr")
        self.assertEqual(_("welcome"), "Bienvenue")
        self.assertEqual(_("not_available"), "Fonction non disponible pour ce modèle/API")

        # English switch
        Translator.set_language("en")
        self.assertEqual(_("welcome"), "Welcome")
        self.assertEqual(_("not_available"), "Function not available for this model/API")

        # Default fallback key test
        self.assertEqual(_("non_existent_key_placeholder", "MyDefault"), "MyDefault")

if __name__ == "__main__":
    unittest.main()
