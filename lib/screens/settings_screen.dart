import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:file_picker/file_picker.dart';
import 'dart:io';
import '../providers/security_provider.dart';
import '../providers/language_provider.dart';
import '../services/database_helper.dart';
import '../providers/property_provider.dart';

class SettingsScreen extends StatefulWidget {
  const SettingsScreen({super.key});

  @override
  State<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends State<SettingsScreen> {
  final _pinController = TextEditingController();

  @override
  void dispose() {
    _pinController.dispose();
    super.dispose();
  }

  void _showSetPinDialog() {
    final lang = Provider.of<LanguageProvider>(context, listen: false);

    showDialog(
      context: context,
      builder: (context) {
        return AlertDialog(
          backgroundColor: const Color(0xFF2B2B2B),
          title: Text(lang.getText('pin_security'), style: const TextStyle(color: Colors.white)),
          content: TextField(
            controller: _pinController,
            keyboardType: TextInputType.number,
            maxLength: 4,
            obscureText: true,
            style: const TextStyle(color: Colors.white),
            decoration: InputDecoration(labelText: lang.getText('enter_pin')),
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.pop(context),
              child: const Text('Annuler', style: TextStyle(color: Colors.white60)),
            ),
            ElevatedButton(
              style: ElevatedButton.styleFrom(backgroundColor: const Color(0xFFFF8C00)),
              onPressed: () async {
                if (_pinController.text.length == 4) {
                  final secProvider = Provider.of<SecurityProvider>(context, listen: false);
                  await secProvider.setPin(_pinController.text);
                  _pinController.clear();
                  if (context.mounted) Navigator.pop(context);
                }
              },
              child: const Text('Enregistrer'),
            ),
          ],
        );
      },
    );
  }

  Future<void> _exportData() async {
    final jsonStr = await DatabaseHelper.instance.exportToJson();
    if (mounted) {
      showDialog(
        context: context,
        builder: (context) => AlertDialog(
          backgroundColor: const Color(0xFF2B2B2B),
          title: const Text('Sauvegarde JSON générée', style: TextStyle(color: Colors.white)),
          content: SingleChildScrollView(
            child: SelectableText(jsonStr, style: const TextStyle(color: Colors.white70, fontSize: 12)),
          ),
          actions: [
            ElevatedButton(
              style: ElevatedButton.styleFrom(backgroundColor: const Color(0xFFFF8C00)),
              onPressed: () => Navigator.pop(context),
              child: const Text('Fermer'),
            ),
          ],
        ),
      );
    }
  }

  Future<void> _importData() async {
    final result = await FilePicker.platform.pickFiles(type: FileType.custom, allowedExtensions: ['json']);
    if (result != null && result.files.single.path != null) {
      final file = File(result.files.single.path!);
      final content = await file.readAsString();
      await DatabaseHelper.instance.importFromJson(content);
      if (mounted) {
        Provider.of<PropertyProvider>(context, listen: false).loadProperties();
        ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Données restaurées avec succès')));
      }
    }
  }

  Future<void> _resetData() async {
    final confirm = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        backgroundColor: const Color(0xFF2B2B2B),
        title: const Text('Réinitialiser toutes les données ?', style: TextStyle(color: Colors.redAccent)),
        content: const Text('Cette action supprimera définitivement tous les logements, compteurs, relevés et recharges.', style: TextStyle(color: Colors.white70)),
        actions: [
          TextButton(onPressed: () => Navigator.pop(context, false), child: const Text('Annuler', style: TextStyle(color: Colors.white60))),
          ElevatedButton(
            style: ElevatedButton.styleFrom(backgroundColor: Colors.red),
            onPressed: () => Navigator.pop(context, true),
            child: const Text('Supprimer Tout'),
          ),
        ],
      ),
    );

    if (confirm == true) {
      await DatabaseHelper.instance.resetAllData();
      if (mounted) {
        Provider.of<PropertyProvider>(context, listen: false).loadProperties();
        ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Toutes les données ont été réinitialisées')));
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final secProvider = Provider.of<SecurityProvider>(context);
    final langProvider = Provider.of<LanguageProvider>(context);

    return SingleChildScrollView(
      padding: const EdgeInsets.all(16.0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(langProvider.getText('security_settings'), style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: Colors.white)),
          const SizedBox(height: 16),

          // Language Choice Selector Card
          Card(
            child: Padding(
              padding: const EdgeInsets.all(16.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      const Icon(Icons.language, color: Color(0xFFFF8C00)),
                      const SizedBox(width: 12),
                      Text(langProvider.getText('language'), style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16, color: Colors.white)),
                    ],
                  ),
                  const SizedBox(height: 12),
                  Row(
                    children: [
                      Expanded(
                        child: ChoiceChip(
                          label: Text(langProvider.getText('french')),
                          selected: langProvider.currentLanguage == 'fr',
                          selectedColor: const Color(0xFFFF8C00),
                          onSelected: (val) {
                            if (val) langProvider.setLanguage('fr');
                          },
                        ),
                      ),
                      const SizedBox(width: 8),
                      Expanded(
                        child: ChoiceChip(
                          label: Text(langProvider.getText('english')),
                          selected: langProvider.currentLanguage == 'en',
                          selectedColor: const Color(0xFFFF8C00),
                          onSelected: (val) {
                            if (val) langProvider.setLanguage('en');
                          },
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
          ),

          const SizedBox(height: 16),

          Card(
            child: ListTile(
              leading: const Icon(Icons.lock_outline, color: Color(0xFFFF8C00)),
              title: Text(langProvider.getText('pin_security')),
              subtitle: Text(secProvider.isPinSet ? langProvider.getText('pin_active') : langProvider.getText('pin_inactive')),
              trailing: ElevatedButton(
                style: ElevatedButton.styleFrom(backgroundColor: secProvider.isPinSet ? Colors.redAccent : const Color(0xFFFF8C00)),
                onPressed: secProvider.isPinSet ? () => secProvider.removePin() : _showSetPinDialog,
                child: Text(secProvider.isPinSet ? langProvider.getText('disable') : langProvider.getText('enable')),
              ),
            ),
          ),

          const SizedBox(height: 16),
          Text(langProvider.getText('data_management'), style: const TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.white)),
          const SizedBox(height: 8),

          Card(
            child: Column(
              children: [
                ListTile(
                  leading: const Icon(Icons.download_outlined, color: Colors.green),
                  title: Text(langProvider.getText('export_data')),
                  onTap: _exportData,
                ),
                const Divider(height: 1),
                ListTile(
                  leading: const Icon(Icons.upload_outlined, color: Colors.blue),
                  title: Text(langProvider.getText('import_data')),
                  onTap: _importData,
                ),
                const Divider(height: 1),
                ListTile(
                  leading: const Icon(Icons.delete_forever_outlined, color: Colors.red),
                  title: Text(langProvider.getText('reset_app')),
                  onTap: _resetData,
                ),
              ],
            ),
          ),

          const SizedBox(height: 24),
          Center(
            child: Text(
              'AKS Conso v1.0.0 🇨🇮\nA.K.S New Technology\n« ${langProvider.getText('slogan')} »',
              textAlign: TextAlign.center,
              style: const TextStyle(color: Colors.white38, fontSize: 12),
            ),
          ),
        ],
      ),
    );
  }
}
