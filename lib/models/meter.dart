enum MeterType { eau, electricite }
enum MeterCategory { classic, prepaid }

class Meter {
  final String id;
  final String propertyId;
  final MeterType type;
  final MeterCategory category;
  final String name;
  final String serialNumber;
  final double initialIndex;
  final double tariffRate; // custom price per unit if applicable, 0 for default tariff
  final double currentBalance; // for prepaid: FCFA or kWh/m3 remaining
  final double dailyAvgConsumption; // estimated daily usage
  final DateTime createdAt;

  Meter({
    required this.id,
    required this.propertyId,
    required this.type,
    required this.category,
    required this.name,
    required this.serialNumber,
    this.initialIndex = 0.0,
    this.tariffRate = 0.0,
    this.currentBalance = 0.0,
    this.dailyAvgConsumption = 0.0,
    required this.createdAt,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'property_id': propertyId,
      'type': type.name,
      'category': category.name,
      'name': name,
      'serial_number': serialNumber,
      'initial_index': initialIndex,
      'tariff_rate': tariffRate,
      'current_balance': currentBalance,
      'daily_avg_consumption': dailyAvgConsumption,
      'created_at': createdAt.toIso8601String(),
    };
  }

  factory Meter.fromMap(Map<String, dynamic> map) {
    return Meter(
      id: map['id'],
      propertyId: map['property_id'],
      type: MeterType.values.firstWhere((e) => e.name == map['type'], orElse: () => MeterType.electricite),
      category: MeterCategory.values.firstWhere((e) => e.name == map['category'], orElse: () => MeterCategory.classic),
      name: map['name'] ?? '',
      serialNumber: map['serial_number'] ?? '',
      initialIndex: (map['initial_index'] as num?)?.toDouble() ?? 0.0,
      tariffRate: (map['tariff_rate'] as num?)?.toDouble() ?? 0.0,
      currentBalance: (map['current_balance'] as num?)?.toDouble() ?? 0.0,
      dailyAvgConsumption: (map['daily_avg_consumption'] as num?)?.toDouble() ?? 0.0,
      createdAt: DateTime.parse(map['created_at']),
    );
  }

  Meter copyWith({
    String? id,
    String? propertyId,
    MeterType? type,
    MeterCategory? category,
    String? name,
    String? serialNumber,
    double? initialIndex,
    double? tariffRate,
    double? currentBalance,
    double? dailyAvgConsumption,
    DateTime? createdAt,
  }) {
    return Meter(
      id: id ?? this.id,
      propertyId: propertyId ?? this.propertyId,
      type: type ?? this.type,
      category: category ?? this.category,
      name: name ?? this.name,
      serialNumber: serialNumber ?? this.serialNumber,
      initialIndex: initialIndex ?? this.initialIndex,
      tariffRate: tariffRate ?? this.tariffRate,
      currentBalance: currentBalance ?? this.currentBalance,
      dailyAvgConsumption: dailyAvgConsumption ?? this.dailyAvgConsumption,
      createdAt: createdAt ?? this.createdAt,
    );
  }
}
