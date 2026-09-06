class Recharge {
  final String id;
  final String meterId;
  final double amountFcfa;
  final double unitsPurchased; // kWh or m3
  final String token;
  final DateTime rechargeDate;

  Recharge({
    required this.id,
    required this.meterId,
    required this.amountFcfa,
    required this.unitsPurchased,
    this.token = '',
    required this.rechargeDate,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'meter_id': meterId,
      'amount_fcfa': amountFcfa,
      'units_purchased': unitsPurchased,
      'token': token,
      'recharge_date': rechargeDate.toIso8601String(),
    };
  }

  factory Recharge.fromMap(Map<String, dynamic> map) {
    return Recharge(
      id: map['id'],
      meterId: map['meter_id'],
      amountFcfa: (map['amount_fcfa'] as num).toDouble(),
      unitsPurchased: (map['units_purchased'] as num).toDouble(),
      token: map['token'] ?? '',
      rechargeDate: DateTime.parse(map['recharge_date']),
    );
  }
}
