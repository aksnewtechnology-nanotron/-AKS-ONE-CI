import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

class LanguageProvider extends ChangeNotifier {
  String _currentLanguage = 'fr'; // 'fr' or 'en'

  String get currentLanguage => _currentLanguage;

  Future<void> initLanguage() async {
    final prefs = await SharedPreferences.getInstance();
    _currentLanguage = prefs.getString('app_language') ?? 'fr';
    notifyListeners();
  }

  Future<void> setLanguage(String langCode) async {
    if (langCode != 'fr' && langCode != 'en') return;
    _currentLanguage = langCode;
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString('app_language', langCode);
    notifyListeners();
  }

  // Helper translations dictionary
  static const Map<String, Map<String, String>> _localizedValues = {
    'fr': {
      'app_title': 'AKS CONSO 🇨🇮',
      'slogan': 'Chaque watt. Chaque goutte. Sous votre contrôle.',
      'home': 'Accueil',
      'analytics': 'Statistiques',
      'settings': 'Paramètres',
      'lock_app': 'Verrouiller L\'Application',
      'enter_pin': 'Entrez votre code PIN à 4 chiffres',
      'pin_incorrect': 'Code PIN incorrect',
      'secured_app': 'AKS Conso Sécurisé',
      'no_property': 'Aucun logement configuré',
      'add_property_hint': 'Ajoutez votre premier logement pour commencer',
      'add_property': 'Ajouter un Logement',
      'your_meters': 'Vos Compteurs',
      'add_meter': 'Compteur',
      'no_meter': 'Aucun compteur configuré dans ce logement',
      'prepaid': 'Prépayé',
      'classic': 'Classique',
      'remaining_balance': 'Solde Restant',
      'estimated_autonomy': 'Autonomie Estimée',
      'last_index': 'Dernier Index',
      'last_bill_est': 'Dernière Facture Est.',
      'unlimited': 'Illimité',
      'days': 'jours',
      'readings': 'Relevés',
      'recharges': 'Recharges',
      'sub_meters': 'Sous-compteurs',
      'new_reading': 'Nouveau Relevé',
      'recharge_btn': 'Recharger',
      'sub_meter_btn': 'Sous-compteur',
      'security_settings': 'Paramètres & Sécurité',
      'pin_security': 'Sécurité par code PIN',
      'pin_active': 'Code PIN actif',
      'pin_inactive': 'Aucun code PIN configuré',
      'enable': 'Activer',
      'disable': 'Désactiver',
      'data_management': 'Gestion des Données',
      'export_data': 'Exporter les données (Sauvegarde JSON)',
      'import_data': 'Importer une sauvegarde JSON',
      'reset_app': 'Réinitialiser l\'application',
      'language': 'Langue / Language',
      'french': 'Français 🇫🇷',
      'english': 'English 🇬🇧',
    },
    'en': {
      'app_title': 'AKS CONSO 🇨🇮',
      'slogan': 'Every watt. Every drop. Under your control.',
      'home': 'Home',
      'analytics': 'Analytics',
      'settings': 'Settings',
      'lock_app': 'Lock Application',
      'enter_pin': 'Enter your 4-digit PIN code',
      'pin_incorrect': 'Incorrect PIN code',
      'secured_app': 'Secured AKS Conso',
      'no_property': 'No property configured',
      'add_property_hint': 'Add your first property to get started',
      'add_property': 'Add Property',
      'your_meters': 'Your Meters',
      'add_meter': 'Meter',
      'no_meter': 'No meter configured in this property',
      'prepaid': 'Prepaid',
      'classic': 'Classic',
      'remaining_balance': 'Remaining Balance',
      'estimated_autonomy': 'Estimated Autonomy',
      'last_index': 'Last Index',
      'last_bill_est': 'Est. Last Bill',
      'unlimited': 'Unlimited',
      'days': 'days',
      'readings': 'Readings',
      'recharges': 'Recharges',
      'sub_meters': 'Sub-meters',
      'new_reading': 'New Reading',
      'recharge_btn': 'Recharge',
      'sub_meter_btn': 'Sub-meter',
      'security_settings': 'Settings & Security',
      'pin_security': 'PIN Security',
      'pin_active': 'PIN code active',
      'pin_inactive': 'No PIN code configured',
      'enable': 'Enable',
      'disable': 'Disable',
      'data_management': 'Data Management',
      'export_data': 'Export Data (JSON Backup)',
      'import_data': 'Import JSON Backup',
      'reset_app': 'Reset Application',
      'language': 'Language / Langue',
      'french': 'Français 🇫🇷',
      'english': 'English 🇬🇧',
    },
  };

  String getText(String key) {
    return _localizedValues[_currentLanguage]?[key] ?? _localizedValues['fr']![key] ?? key;
  }
}
