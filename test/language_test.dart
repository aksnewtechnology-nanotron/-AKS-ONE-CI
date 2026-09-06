import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:aksconso/providers/language_provider.dart';

void main() {
  setUpAll(() {
    SharedPreferences.setMockInitialValues({});
  });

  test('LanguageProvider defaults to French and toggles to English', () async {
    final langProvider = LanguageProvider();
    await langProvider.initLanguage();

    expect(langProvider.currentLanguage, equals('fr'));
    expect(langProvider.getText('app_title'), equals('AKS CONSO 🇨🇮'));

    await langProvider.setLanguage('en');
    expect(langProvider.currentLanguage, equals('en'));
    expect(langProvider.getText('home'), equals('Home'));
  });
}
