import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:crypto/crypto.dart';
import 'dart:convert';

class SecurityProvider extends ChangeNotifier {
  bool _isPinSet = false;
  bool _isLocked = true;
  String? _pinHash;

  bool get isPinSet => _isPinSet;
  bool get isLocked => _isLocked;

  Future<void> initSecurity() async {
    final prefs = await SharedPreferences.getInstance();
    _pinHash = prefs.getString('user_pin_hash');
    _isPinSet = _pinHash != null && _pinHash!.isNotEmpty;
    _isLocked = _isPinSet; // If PIN is set, default locked on launch
    notifyListeners();
  }

  String _hashPin(String pin) {
    final bytes = utf8.encode(pin);
    return sha256.convert(bytes).toString();
  }

  Future<bool> setPin(String newPin) async {
    if (newPin.length != 4) return false;
    final prefs = await SharedPreferences.getInstance();
    _pinHash = _hashPin(newPin);
    await prefs.setString('user_pin_hash', _pinHash!);
    _isPinSet = true;
    _isLocked = false;
    notifyListeners();
    return true;
  }

  bool verifyPin(String pin) {
    if (_pinHash == null) return true;
    if (_hashPin(pin) == _pinHash) {
      _isLocked = false;
      notifyListeners();
      return true;
    }
    return false;
  }

  Future<void> removePin() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove('user_pin_hash');
    _pinHash = null;
    _isPinSet = false;
    _isLocked = false;
    notifyListeners();
  }

  void lockApp() {
    if (_isPinSet) {
      _isLocked = true;
      notifyListeners();
    }
  }
}
