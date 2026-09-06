import 'package:flutter/material.dart';

class AppTheme {
  // Brand Palette
  static const Color primaryRed = Color(0xFFFF0000);
  static const Color primaryYellow = Color(0xFFFFFF00);
  static const Color primaryOrange = Color(0xFFFF8C00);
  static const Color primaryGreen = Color(0xFF008000);
  static const Color primaryBlue = Color(0xFF0000FF);
  static const Color darkBackground = Color(0xFF1A1A1A);
  static const Color cardDark = Color(0xFF2B2B2B);
  static const Color textWhite = Color(0xFFFFFFFF);
  static const Color textLightGrey = Color(0xFFCCCCCC);

  static ThemeData get darkTheme {
    return ThemeData(
      useMaterial3: true,
      brightness: Brightness.dark,
      scaffoldBackgroundColor: darkBackground,
      colorScheme: const ColorScheme.dark(
        primary: primaryOrange,
        secondary: primaryYellow,
        surface: cardDark,
        error: primaryRed,
      ),
      appBarTheme: const AppBarTheme(
        backgroundColor: cardDark,
        elevation: 0,
        centerTitle: true,
        titleTextStyle: TextStyle(
          color: textWhite,
          fontSize: 18,
          fontWeight: FontWeight.bold,
        ),
      ),
      cardTheme: CardThemeData(
        color: cardDark,
        elevation: 2,
        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
      ),
      floatingActionButtonTheme: const FloatingActionButtonThemeData(
        backgroundColor: primaryOrange,
        foregroundColor: textWhite,
      ),
      inputDecorationTheme: InputDecorationTheme(
        filled: true,
        fillColor: const Color(0xFF222222),
        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(12),
          borderSide: const BorderSide(color: Colors.white24),
        ),
        enabledBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(12),
          borderSide: const BorderSide(color: Colors.white24),
        ),
        focusedBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(12),
          borderSide: const BorderSide(color: primaryOrange, width: 2),
        ),
        labelStyle: const TextStyle(color: textLightGrey),
      ),
    );
  }
}
