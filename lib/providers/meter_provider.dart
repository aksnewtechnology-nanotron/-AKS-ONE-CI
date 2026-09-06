import 'package:flutter/material.dart';
import '../models/meter.dart';
import '../models/sub_meter.dart';
import '../models/reading.dart';
import '../models/recharge.dart';
import '../services/database_helper.dart';
import '../services/tariff_engine.dart';

class MeterProvider extends ChangeNotifier {
  List<Meter> _meters = [];
  final Map<String, List<SubMeter>> _subMeters = {};
  final Map<String, List<Reading>> _readings = {};
  final Map<String, List<Recharge>> _recharges = {};
  bool _isLoading = false;

  List<Meter> get meters => _meters;
  bool get isLoading => _isLoading;

  List<SubMeter> getSubMetersForMeter(String meterId) => _subMeters[meterId] ?? [];
  List<Reading> getReadingsForMeter(String meterId) => _readings[meterId] ?? [];
  List<Recharge> getRechargesForMeter(String meterId) => _recharges[meterId] ?? [];

  Future<void> loadMetersForProperty(String propertyId) async {
    _isLoading = true;
    notifyListeners();

    _meters = await DatabaseHelper.instance.getMeters(propertyId);
    for (var meter in _meters) {
      _subMeters[meter.id] = await DatabaseHelper.instance.getSubMeters(meter.id);
      _readings[meter.id] = await DatabaseHelper.instance.getReadings(meter.id);
      _recharges[meter.id] = await DatabaseHelper.instance.getRecharges(meter.id);
    }

    _isLoading = false;
    notifyListeners();
  }

  Future<void> addMeter({
    required String propertyId,
    required MeterType type,
    required MeterCategory category,
    required String name,
    required String serialNumber,
    double initialIndex = 0.0,
    double initialBalance = 0.0,
  }) async {
    final meter = Meter(
      id: DateTime.now().millisecondsSinceEpoch.toString(),
      propertyId: propertyId,
      type: type,
      category: category,
      name: name,
      serialNumber: serialNumber,
      initialIndex: initialIndex,
      currentBalance: initialBalance,
      createdAt: DateTime.now(),
    );
    await DatabaseHelper.instance.insertMeter(meter);
    await loadMetersForProperty(propertyId);
  }

  Future<void> deleteMeter(String meterId, String propertyId) async {
    await DatabaseHelper.instance.deleteMeter(meterId);
    await loadMetersForProperty(propertyId);
  }

  // --- Sub-Meters ---
  Future<void> addSubMeter({
    required String parentMeterId,
    required String propertyId,
    required String name,
    required String tenantName,
    required double percentageShare,
    required double initialIndex,
  }) async {
    final subMeter = SubMeter(
      id: DateTime.now().millisecondsSinceEpoch.toString(),
      parentMeterId: parentMeterId,
      name: name,
      tenantName: tenantName,
      percentageShare: percentageShare,
      initialIndex: initialIndex,
      currentIndex: initialIndex,
      createdAt: DateTime.now(),
    );
    await DatabaseHelper.instance.insertSubMeter(subMeter);
    await loadMetersForProperty(propertyId);
  }

  // --- Add Reading ---
  Future<void> addReading({
    required Meter meter,
    required double newIndex,
    String? subMeterId,
    String notes = '',
  }) async {
    double lastIndex = meter.initialIndex;
    final readingsList = _readings[meter.id] ?? [];
    if (readingsList.isNotEmpty) {
      lastIndex = readingsList.first.indexValue;
    }

    double consumption = newIndex - lastIndex;
    if (consumption < 0) consumption = 0;

    final tariffResult = TariffEngine.calculateCost(
      type: meter.type,
      consumption: consumption,
      customRate: meter.tariffRate,
    );

    final reading = Reading(
      id: DateTime.now().millisecondsSinceEpoch.toString(),
      meterId: meter.id,
      subMeterId: subMeterId,
      indexValue: newIndex,
      consumption: consumption,
      estimatedCostFcfa: tariffResult.totalAmountFcfa,
      readingDate: DateTime.now(),
      notes: notes,
    );

    await DatabaseHelper.instance.insertReading(reading);

    if (subMeterId != null) {
      final subMetersList = _subMeters[meter.id] ?? [];
      final sm = subMetersList.firstWhere((element) => element.id == subMeterId);
      final updatedSm = sm.copyWith(currentIndex: newIndex);
      await DatabaseHelper.instance.updateSubMeter(updatedSm);
    }

    await loadMetersForProperty(meter.propertyId);
  }

  // --- Add Recharge ---
  Future<void> addRecharge({
    required Meter meter,
    required double amountFcfa,
    required double unitsPurchased,
    required String token,
  }) async {
    final recharge = Recharge(
      id: DateTime.now().millisecondsSinceEpoch.toString(),
      meterId: meter.id,
      amountFcfa: amountFcfa,
      unitsPurchased: unitsPurchased,
      token: token,
      rechargeDate: DateTime.now(),
    );

    await DatabaseHelper.instance.insertRecharge(recharge);

    final rechargesList = [recharge, ...?_recharges[meter.id]];
    double totalUnits30Days = 0;
    for (var r in rechargesList) {
      if (DateTime.now().difference(r.rechargeDate).inDays <= 30) {
        totalUnits30Days += r.unitsPurchased;
      }
    }
    double dailyAvg = totalUnits30Days > 0 ? (totalUnits30Days / 30.0) : meter.dailyAvgConsumption;

    final updatedMeter = meter.copyWith(
      currentBalance: meter.currentBalance + unitsPurchased,
      dailyAvgConsumption: dailyAvg > 0 ? dailyAvg : 2.5,
    );

    await DatabaseHelper.instance.updateMeter(updatedMeter);
    await loadMetersForProperty(meter.propertyId);
  }
}
