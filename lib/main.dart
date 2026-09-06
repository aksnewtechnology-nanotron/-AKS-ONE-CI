import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'utils/app_theme.dart';
import 'providers/property_provider.dart';
import 'providers/meter_provider.dart';
import 'providers/security_provider.dart';
import 'providers/language_provider.dart';
import 'screens/pin_lock_screen.dart';
import 'screens/dashboard_screen.dart';
import 'screens/analytics_screen.dart';
import 'screens/settings_screen.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  runApp(const AKSConsoApp());
}

class AKSConsoApp extends StatelessWidget {
  const AKSConsoApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (_) => PropertyProvider()..loadProperties()),
        ChangeNotifierProvider(create: (_) => MeterProvider()),
        ChangeNotifierProvider(create: (_) => SecurityProvider()..initSecurity()),
        ChangeNotifierProvider(create: (_) => LanguageProvider()..initLanguage()),
      ],
      child: MaterialApp(
        title: 'AKS Conso',
        theme: AppTheme.darkTheme,
        debugShowCheckedModeBanner: false,
        home: const PinLockScreen(
          child: MainNavigationShell(),
        ),
      ),
    );
  }
}

class MainNavigationShell extends StatefulWidget {
  const MainNavigationShell({super.key});

  @override
  State<MainNavigationShell> createState() => _MainNavigationShellState();
}

class _MainNavigationShellState extends State<MainNavigationShell> {
  int _currentIndex = 0;

  final List<Widget> _screens = const [
    DashboardScreen(),
    AnalyticsScreen(),
    SettingsScreen(),
  ];

  @override
  Widget build(BuildContext context) {
    final lang = Provider.of<LanguageProvider>(context);

    return Scaffold(
      appBar: AppBar(
        title: Text(lang.getText('app_title')),
        actions: [
          Consumer<SecurityProvider>(
            builder: (context, sec, _) {
              if (!sec.isPinSet) return const SizedBox();
              return IconButton(
                icon: const Icon(Icons.lock_outline, color: Color(0xFFFF8C00)),
                onPressed: () => sec.lockApp(),
                tooltip: lang.getText('lock_app'),
              );
            },
          ),
        ],
      ),
      body: _screens[_currentIndex],
      bottomNavigationBar: BottomNavigationBar(
        currentIndex: _currentIndex,
        onTap: (index) => setState(() => _currentIndex = index),
        backgroundColor: const Color(0xFF2B2B2B),
        selectedItemColor: const Color(0xFFFF8C00),
        unselectedItemColor: Colors.white60,
        items: [
          BottomNavigationBarItem(icon: const Icon(Icons.dashboard_outlined), label: lang.getText('home')),
          BottomNavigationBarItem(icon: const Icon(Icons.bar_chart_outlined), label: lang.getText('analytics')),
          BottomNavigationBarItem(icon: const Icon(Icons.settings_outlined), label: lang.getText('settings')),
        ],
      ),
    );
  }
}
