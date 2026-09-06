class Reading {
  final String id;
  final String meterId;
  final String? subMeterId;
  final double indexValue;
  final double consumption;
  final double estimatedCostFcfa;
  final DateTime readingDate;
  final String notes;

  Reading({
    required this.id,
    required this.meterId,
    this.subMeterId,
    required this.indexValue,
    required this.consumption,
    required this.estimatedCostFcfa,
    required this.readingDate,
    this.notes = '',
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'meter_id': meterId,
      'sub_meter_id': subMeterId,
      'index_value': indexValue,
      'consumption': consumption,
      'estimated_cost_fcfa': estimatedCostFcfa,
      'reading_date': readingDate.toIso8601String(),
      'notes': notes,
    };
  }

  factory Reading.fromMap(Map<String, dynamic> map) {
    return Reading(
      id: map['id'],
      meterId: map['meter_id'],
      subMeterId: map['sub_meter_id'],
      indexValue: (map['index_value'] as num).toDouble(),
      consumption: (map['consumption'] as num).toDouble(),
      estimatedCostFcfa: (map['estimated_cost_fcfa'] as num).toDouble(),
      readingDate: DateTime.parse(map['reading_date']),
      notes: map['notes'] ?? '',
    );
  }
}
