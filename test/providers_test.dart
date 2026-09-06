import 'package:flutter_test/flutter_test.dart';
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:aksconso/models/meter.dart';
import 'package:aksconso/services/database_helper.dart';
import 'package:aksconso/providers/property_provider.dart';
import 'package:aksconso/providers/meter_provider.dart';

void main() {
  setUpAll(() {
    sqfliteFfiInit();
    databaseFactory = databaseFactoryFfi;
  });

  setUp(() async {
    await DatabaseHelper.instance.resetAllData();
  });

  group('State Providers Tests', () {
    test('PropertyProvider CRUD & selection', () async {
      final provider = PropertyProvider();
      await provider.loadProperties();
      expect(provider.properties.isEmpty, isTrue);

      await provider.addProperty('Maison Principal', 'Yopougon Selmer');
      expect(provider.properties.length, equals(1));
      expect(provider.selectedProperty?.name, equals('Maison Principal'));
    });

    test('MeterProvider readings & recharges', () async {
      final propProvider = PropertyProvider();
      await propProvider.addProperty('Appartement Plateau', 'Abidjan Plateau');
      final propId = propProvider.selectedProperty!.id;

      final meterProvider = MeterProvider();
      await meterProvider.addMeter(
        propertyId: propId,
        type: MeterType.electricite,
        category: MeterCategory.prepaid,
        name: 'Compteur Séjour',
        serialNumber: '54129900',
        initialIndex: 10.0,
        initialBalance: 50.0,
      );

      expect(meterProvider.meters.length, equals(1));
      final meter = meterProvider.meters.first;

      // Add Reading
      await meterProvider.addReading(meter: meter, newIndex: 25.0);
      final readings = meterProvider.getReadingsForMeter(meter.id);
      expect(readings.length, equals(1));
      expect(readings.first.consumption, equals(15.0));

      // Add Recharge
      await meterProvider.addRecharge(
        meter: meter,
        amountFcfa: 2000,
        unitsPurchased: 25.0,
        token: '9900-1122-3344',
      );
      final recharges = meterProvider.getRechargesForMeter(meter.id);
      expect(recharges.length, equals(1));
    });
  });
}
