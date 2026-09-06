import 'package:flutter_test/flutter_test.dart';
import 'package:aksconso/models/meter.dart';
import 'package:aksconso/services/tariff_engine.dart';

void main() {
  group('TariffEngine Tests', () {
    test('CIE Electricity Tranche Calculations', () {
      // Social tranche (50 kWh)
      final resSocial = TariffEngine.calculateCost(
        type: MeterType.electricite,
        consumption: 50.0,
      );
      expect(resSocial.baseAmountFcfa, closeTo(50 * 36.33, 0.1));
      expect(resSocial.trancheBreakdown.containsKey('Tranche Sociale (0-80 kWh)'), isTrue);

      // Higher consumption (250 kWh)
      final resHigh = TariffEngine.calculateCost(
        type: MeterType.electricite,
        consumption: 250.0,
      );
      expect(resHigh.trancheBreakdown.length, equals(3));
      expect(resHigh.totalAmountFcfa, greaterThan(resHigh.baseAmountFcfa));
    });

    test('SODECI Water Tranche Calculations', () {
      final resWater = TariffEngine.calculateCost(
        type: MeterType.eau,
        consumption: 25.0, // 18m3 T1 + 7m3 T2
      );
      expect(resWater.trancheBreakdown.containsKey('Tranche Sociale (0-18 m³)'), isTrue);
      expect(resWater.trancheBreakdown.containsKey('Tranche Nationale (19-30 m³)'), isTrue);
      expect(resWater.totalAmountFcfa, greaterThan(resWater.baseAmountFcfa));
    });

    test('Sub-meter Share Calculation', () {
      final sharePerc = TariffEngine.calculateSubMeterShare(
        parentConsumption: 100,
        parentCost: 10000,
        subMeterConsumption: 30,
        percentageShare: 30.0,
      );
      expect(sharePerc, equals(3000.0));

      final shareIndex = TariffEngine.calculateSubMeterShare(
        parentConsumption: 100,
        parentCost: 10000,
        subMeterConsumption: 25,
        percentageShare: 0.0,
      );
      expect(shareIndex, equals(2500.0));
    });

    test('Prepaid Autonomy Estimation', () {
      final autonomyLow = TariffEngine.estimatePrepaidAutonomy(
        remainingBalanceUnits: 10.0,
        dailyAvgConsumption: 3.0, // ~3.33 days
      );
      expect(autonomyLow['status'], equals('low'));

      final autonomyCritical = TariffEngine.estimatePrepaidAutonomy(
        remainingBalanceUnits: 3.0,
        dailyAvgConsumption: 3.0, // 1 day
      );
      expect(autonomyCritical['status'], equals('critical'));
    });
  });
}
