import 'package:sqflite/sqflite.dart';
import 'package:path/path.dart';
import 'dart:convert';
import '../models/property.dart';
import '../models/meter.dart';
import '../models/sub_meter.dart';
import '../models/reading.dart';
import '../models/recharge.dart';

class DatabaseHelper {
  static final DatabaseHelper instance = DatabaseHelper._init();
  static Database? _database;

  DatabaseHelper._init();

  Future<Database> get database async {
    if (_database != null) return _database!;
    _database = await _initDB('aksconso.db');
    return _database!;
  }

  Future<Database> _initDB(String filePath) async {
    final dbPath = await getDatabasesPath();
    final path = join(dbPath, filePath);

    return await openDatabase(
      path,
      version: 1,
      onCreate: _createDB,
    );
  }

  Future<void> _createDB(Database db, int version) async {
    await db.execute('''
      CREATE TABLE properties (
        id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        address TEXT,
        created_at TEXT NOT NULL
      )
    ''');

    await db.execute('''
      CREATE TABLE meters (
        id TEXT PRIMARY KEY,
        property_id TEXT NOT NULL,
        type TEXT NOT NULL,
        category TEXT NOT NULL,
        name TEXT NOT NULL,
        serial_number TEXT,
        initial_index REAL DEFAULT 0.0,
        tariff_rate REAL DEFAULT 0.0,
        current_balance REAL DEFAULT 0.0,
        daily_avg_consumption REAL DEFAULT 0.0,
        created_at TEXT NOT NULL,
        FOREIGN KEY (property_id) REFERENCES properties (id) ON DELETE CASCADE
      )
    ''');

    await db.execute('''
      CREATE TABLE sub_meters (
        id TEXT PRIMARY KEY,
        parent_meter_id TEXT NOT NULL,
        name TEXT NOT NULL,
        tenant_name TEXT,
        percentage_share REAL DEFAULT 0.0,
        initial_index REAL DEFAULT 0.0,
        current_index REAL DEFAULT 0.0,
        created_at TEXT NOT NULL,
        FOREIGN KEY (parent_meter_id) REFERENCES meters (id) ON DELETE CASCADE
      )
    ''');

    await db.execute('''
      CREATE TABLE readings (
        id TEXT PRIMARY KEY,
        meter_id TEXT NOT NULL,
        sub_meter_id TEXT,
        index_value REAL NOT NULL,
        consumption REAL NOT NULL,
        estimated_cost_fcfa REAL NOT NULL,
        reading_date TEXT NOT NULL,
        notes TEXT,
        FOREIGN KEY (meter_id) REFERENCES meters (id) ON DELETE CASCADE
      )
    ''');

    await db.execute('''
      CREATE TABLE recharges (
        id TEXT PRIMARY KEY,
        meter_id TEXT NOT NULL,
        amount_fcfa REAL NOT NULL,
        units_purchased REAL NOT NULL,
        token TEXT,
        recharge_date TEXT NOT NULL,
        FOREIGN KEY (meter_id) REFERENCES meters (id) ON DELETE CASCADE
      )
    ''');
  }

  // --- Properties ---
  Future<int> insertProperty(Property property) async {
    final db = await instance.database;
    return await db.insert('properties', property.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
  }

  Future<List<Property>> getProperties() async {
    final db = await instance.database;
    final maps = await db.query('properties', orderBy: 'created_at DESC');
    return maps.map((m) => Property.fromMap(m)).toList();
  }

  Future<int> deleteProperty(String id) async {
    final db = await instance.database;
    return await db.delete('properties', where: 'id = ?', whereArgs: [id]);
  }

  // --- Meters ---
  Future<int> insertMeter(Meter meter) async {
    final db = await instance.database;
    return await db.insert('meters', meter.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
  }

  Future<List<Meter>> getMeters(String propertyId) async {
    final db = await instance.database;
    final maps = await db.query('meters', where: 'property_id = ?', whereArgs: [propertyId], orderBy: 'created_at DESC');
    return maps.map((m) => Meter.fromMap(m)).toList();
  }

  Future<int> updateMeter(Meter meter) async {
    final db = await instance.database;
    return await db.update('meters', meter.toMap(), where: 'id = ?', whereArgs: [meter.id]);
  }

  Future<int> deleteMeter(String id) async {
    final db = await instance.database;
    return await db.delete('meters', where: 'id = ?', whereArgs: [id]);
  }

  // --- Sub-Meters ---
  Future<int> insertSubMeter(SubMeter subMeter) async {
    final db = await instance.database;
    return await db.insert('sub_meters', subMeter.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
  }

  Future<List<SubMeter>> getSubMeters(String parentMeterId) async {
    final db = await instance.database;
    final maps = await db.query('sub_meters', where: 'parent_meter_id = ?', whereArgs: [parentMeterId], orderBy: 'created_at DESC');
    return maps.map((m) => SubMeter.fromMap(m)).toList();
  }

  Future<int> updateSubMeter(SubMeter subMeter) async {
    final db = await instance.database;
    return await db.update('sub_meters', subMeter.toMap(), where: 'id = ?', whereArgs: [subMeter.id]);
  }

  Future<int> deleteSubMeter(String id) async {
    final db = await instance.database;
    return await db.delete('sub_meters', where: 'id = ?', whereArgs: [id]);
  }

  // --- Readings ---
  Future<int> insertReading(Reading reading) async {
    final db = await instance.database;
    return await db.insert('readings', reading.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
  }

  Future<List<Reading>> getReadings(String meterId) async {
    final db = await instance.database;
    final maps = await db.query('readings', where: 'meter_id = ?', whereArgs: [meterId], orderBy: 'reading_date DESC');
    return maps.map((m) => Reading.fromMap(m)).toList();
  }

  // --- Recharges ---
  Future<int> insertRecharge(Recharge recharge) async {
    final db = await instance.database;
    return await db.insert('recharges', recharge.toMap(), conflictAlgorithm: ConflictAlgorithm.replace);
  }

  Future<List<Recharge>> getRecharges(String meterId) async {
    final db = await instance.database;
    final maps = await db.query('recharges', where: 'meter_id = ?', whereArgs: [meterId], orderBy: 'recharge_date DESC');
    return maps.map((m) => Recharge.fromMap(m)).toList();
  }

  // --- Backup & Restore & Reset ---
  Future<String> exportToJson() async {
    final db = await instance.database;
    final properties = await db.query('properties');
    final meters = await db.query('meters');
    final subMeters = await db.query('sub_meters');
    final readings = await db.query('readings');
    final recharges = await db.query('recharges');

    final data = {
      'version': 1,
      'exported_at': DateTime.now().toIso8601String(),
      'properties': properties,
      'meters': meters,
      'sub_meters': subMeters,
      'readings': readings,
      'recharges': recharges,
    };

    return jsonEncode(data);
  }

  Future<void> importFromJson(String jsonString) async {
    final db = await instance.database;
    final data = jsonDecode(jsonString) as Map<String, dynamic>;

    await db.transaction((txn) async {
      await txn.delete('recharges');
      await txn.delete('readings');
      await txn.delete('sub_meters');
      await txn.delete('meters');
      await txn.delete('properties');

      if (data['properties'] != null) {
        for (var p in data['properties']) {
          await txn.insert('properties', Map<String, dynamic>.from(p));
        }
      }
      if (data['meters'] != null) {
        for (var m in data['meters']) {
          await txn.insert('meters', Map<String, dynamic>.from(m));
        }
      }
      if (data['sub_meters'] != null) {
        for (var sm in data['sub_meters']) {
          await txn.insert('sub_meters', Map<String, dynamic>.from(sm));
        }
      }
      if (data['readings'] != null) {
        for (var r in data['readings']) {
          await txn.insert('readings', Map<String, dynamic>.from(r));
        }
      }
      if (data['recharges'] != null) {
        for (var rc in data['recharges']) {
          await txn.insert('recharges', Map<String, dynamic>.from(rc));
        }
      }
    });
  }

  Future<void> resetAllData() async {
    final db = await instance.database;
    await db.transaction((txn) async {
      await txn.delete('recharges');
      await txn.delete('readings');
      await txn.delete('sub_meters');
      await txn.delete('meters');
      await txn.delete('properties');
    });
  }
}
