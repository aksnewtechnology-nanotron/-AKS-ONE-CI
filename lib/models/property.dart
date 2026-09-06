class Property {
  final String id;
  final String name;
  final String address;
  final DateTime createdAt;

  Property({
    required this.id,
    required this.name,
    required this.address,
    required this.createdAt,
  });

  Map<String, dynamic> toMap() {
    return {
      'id': id,
      'name': name,
      'address': address,
      'created_at': createdAt.toIso8601String(),
    };
  }

  factory Property.fromMap(Map<String, dynamic> map) {
    return Property(
      id: map['id'],
      name: map['name'],
      address: map['address'] ?? '',
      createdAt: DateTime.parse(map['created_at']),
    );
  }
}
