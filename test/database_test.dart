import 'package:flutter_test/flutter_test.dart';
import 'package:sqflite_common_ffi/sqflite_ffi.dart';
import 'package:aksconso/models/property.dart';
import 'package:aksconso/models/meter.dart';
import 'package:aksconso/models/sub_meter.dart';
import 'package:aksconso/models/reading.dart';
import 'package:aksconso/models/recharge.dart';
import 'package:aksconso/services/database_helper.dart';

void main() {
  setUpAll(() {
    sqfliteFfiInit();
    databaseFactory = databaseFactoryFfi;
  });

  setUp(() async {
    await DatabaseHelper.instance.resetAllData();
  });

  test('Database CRUD, Backup and Reset Operations', () async {
    final dbHelper = DatabaseHelper.instance;

    // Create Property
    final prop = Property(
      id: 'p1',
      name: 'Villa Cocody',
      address: 'Abidjan Cocody Block 10',
      createdAt: DateTime.now(),
    );
    await dbHelper.insertProperty(prop);
    final props = await dbHelper.getProperties();
    expect(props.length, equals(1));
    expect(props.first.name, equals('Villa Cocody'));

    // Create Meter
    final meter = Meter(
      id: 'm1',
      propertyId: 'p1',
      type: MeterType.electricite,
      category: MeterCategory.prepaid,
      name: 'Compteur Principal CIE',
      serialNumber: 'CIE-998811',
      initialIndex: 100.0,
      createdAt: DateTime.now(),
    );
    await dbHelper.insertMeter(meter);
    final meters = await dbHelper.getMeters('p1');
    expect(meters.length, equals(1));
    expect(meters.first.serialNumber, equals('CIE-998811'));

    // Create SubMeter
    final subMeter = SubMeter(
      id: 'sm1',
      parentMeterId: 'm1',
      name: 'Studio Studio 1',
      tenantName: 'Kouassi Jean',
      percentageShare: 35.0,
      createdAt: DateTime.now(),
    );
    await dbHelper.insertSubMeter(subMeter);
    final subMeters = await dbHelper.getSubMeters('m1');
    expect(subMeters.length, equals(1));
    expect(subMeters.first.tenantName, equals('Kouassi Jean'));

    // Create Reading
    final reading = Reading(
      id: 'r1',
      meterId: 'm1',
      indexValue: 150.0,
      consumption: 50.0,
      estimatedCostFcfa: 4000.0,
      readingDate: DateTime.now(),
    );
    await dbHelper.insertReading(reading);
    final readings = await dbHelper.getReadings('m1');
    expect(readings.length, equals(1));

    // Create Recharge
    final recharge = Recharge(
      id: 'rc1',
      meterId: 'm1',
      amountFcfa: 5000.0,
      unitsPurchased: 65.0,
      token: '1234-5678-9012-3456',
      rechargeDate: DateTime.now(),
    );
    await dbHelper.insertRecharge(recharge);
    final recharges = await dbHelper.getRecharges('m1');
    expect(recharges.length, equals(1));

    // Test Export JSON
    final jsonExport = await dbHelper.exportToJson();
    expect(jsonExport.contains('Villa Cocody'), isTrue);

    // Test Reset
    await dbHelper.resetAllData();
    final emptyProps = await dbHelper.getProperties();
    expect(emptyProps.isEmpty, isTrue);

    // Test Import JSON
    await dbHelper.importFromJson(jsonExport);
    final restoredProps = await dbHelper.getProperties();
    expect(restoredProps.length, equals(1));
  });
}
