import 'package:flutter_test/flutter_test.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:aksconso/main.dart';

void main() {
  setUpAll(() {
    SharedPreferences.setMockInitialValues({});
  });

  testWidgets('AKSConsoApp Smoke Test', (WidgetTester tester) async {
    await tester.pumpWidget(const AKSConsoApp());
    await tester.pumpAndSettle();
    expect(find.text('AKS Conso Sécurisé'), findsOneWidget);
  });
}
