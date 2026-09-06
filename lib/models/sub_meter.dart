class SubMeter {
  final String id;
  final String parentMeterId;
  final String name;
  final String tenantName;
  final double percentageShare; // percentage of main bill if shared (e.g. 30.0%)
  final double initialIndex;
  final double currentIndex;
  final DateTime createdAt;

  SubMeter({
    required this.id,
    required this.parentMeterId,
    required this.name,
    required this.tenantName,
    this.percentageShare = 0.0,
    this.initialIndex = 0.0,
    this.currentIndex = 0.0,
    required this.createdAt,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'parent_meter_id': parentMeterId,
      'name': name,
      'tenant_name': tenantName,
      'percentage_share': percentageShare,
      'initial_index': initialIndex,
      'current_index': currentIndex,
      'created_at': createdAt.toIso8601String(),
    };
  }

  factory SubMeter.fromMap(Map<String, dynamic> map) {
    return SubMeter(
      id: map['id'],
      parentMeterId: map['parent_meter_id'],
      name: map['name'] ?? '',
      tenantName: map['tenant_name'] ?? '',
      percentageShare: (map['percentage_share'] as num?)?.toDouble() ?? 0.0,
      initialIndex: (map['initial_index'] as num?)?.toDouble() ?? 0.0,
      currentIndex: (map['current_index'] as num?)?.toDouble() ?? 0.0,
      createdAt: DateTime.parse(map['created_at']),
    );
  }

  SubMeter copyWith({
    String? id,
    String? parentMeterId,
    String? name,
    String? tenantName,
    double? percentageShare,
    double? initialIndex,
    double? currentIndex,
    DateTime? createdAt,
  }) {
    return SubMeter(
      id: id ?? this.id,
      parentMeterId: parentMeterId ?? this.parentMeterId,
      name: name ?? this.name,
      tenantName: tenantName ?? this.tenantName,
      percentageShare: percentageShare ?? this.percentageShare,
      initialIndex: initialIndex ?? this.initialIndex,
      currentIndex: currentIndex ?? this.currentIndex,
      createdAt: createdAt ?? this.createdAt,
    );
  }
}
