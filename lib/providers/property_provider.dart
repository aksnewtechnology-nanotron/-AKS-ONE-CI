import 'package:flutter/material.dart';
import '../models/property.dart';
import '../services/database_helper.dart';

class PropertyProvider extends ChangeNotifier {
  List<Property> _properties = [];
  Property? _selectedProperty;
  bool _isLoading = false;

  List<Property> get properties => _properties;
  Property? get selectedProperty => _selectedProperty;
  bool get isLoading => _isLoading;

  Future<void> loadProperties() async {
    _isLoading = true;
    notifyListeners();

    _properties = await DatabaseHelper.instance.getProperties();
    if (_properties.isNotEmpty) {
      if (_selectedProperty == null || !_properties.any((p) => p.id == _selectedProperty!.id)) {
        _selectedProperty = _properties.first;
      }
    } else {
      _selectedProperty = null;
    }

    _isLoading = false;
    notifyListeners();
  }

  void selectProperty(Property property) {
    _selectedProperty = property;
    notifyListeners();
  }

  Future<void> addProperty(String name, String address) async {
    final property = Property(
      id: DateTime.now().millisecondsSinceEpoch.toString(),
      name: name,
      address: address,
      createdAt: DateTime.now(),
    );
    await DatabaseHelper.instance.insertProperty(property);
    await loadProperties();
  }

  Future<void> deleteProperty(String id) async {
    await DatabaseHelper.instance.deleteProperty(id);
    await loadProperties();
  }
}
