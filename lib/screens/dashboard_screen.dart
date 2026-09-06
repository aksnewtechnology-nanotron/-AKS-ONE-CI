import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import '../providers/property_provider.dart';
import '../providers/meter_provider.dart';
import '../models/meter.dart';
import '../services/tariff_engine.dart';
import 'meter_detail_screen.dart';

class DashboardScreen extends StatefulWidget {
  const DashboardScreen({super.key});

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  final _propertyNameController = TextEditingController();
  final _propertyAddressController = TextEditingController();
  final _meterNameController = TextEditingController();
  final _serialController = TextEditingController();
  final _initialIndexController = TextEditingController();
  final _initialBalanceController = TextEditingController();

  MeterType _selectedType = MeterType.electricite;
  MeterCategory _selectedCategory = MeterCategory.classic;

  @override
  void dispose() {
    _propertyNameController.dispose();
    _propertyAddressController.dispose();
    _meterNameController.dispose();
    _serialController.dispose();
    _initialIndexController.dispose();
    _initialBalanceController.dispose();
    super.dispose();
  }

  void _showAddPropertyDialog() {
    showDialog(
      context: context,
      builder: (context) {
        return AlertDialog(
          backgroundColor: const Color(0xFF2B2B2B),
          title: const Text('Nouveau Logement', style: TextStyle(color: Colors.white)),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(
                controller: _propertyNameController,
                style: const TextStyle(color: Colors.white),
                decoration: const InputDecoration(labelText: 'Nom (ex: Maison Principal)'),
              ),
              const SizedBox(height: 12),
              TextField(
                controller: _propertyAddressController,
                style: const TextStyle(color: Colors.white),
                decoration: const InputDecoration(labelText: 'Adresse / Ville (ex: Cocody)'),
              ),
            ],
          ),
          actions: [
            TextButton(
              onPressed: () => Navigator.pop(context),
              child: const Text('Annuler', style: TextStyle(color: Colors.white60)),
            ),
            ElevatedButton(
              style: ElevatedButton.styleFrom(backgroundColor: const Color(0xFFFF8C00)),
              onPressed: () async {
                if (_propertyNameController.text.isNotEmpty) {
                  final propProvider = Provider.of<PropertyProvider>(context, listen: false);
                  await propProvider.addProperty(_propertyNameController.text, _propertyAddressController.text);
                  _propertyNameController.clear();
                  _propertyAddressController.clear();
                  if (context.mounted) Navigator.pop(context);
                }
              },
              child: const Text('Créer'),
            ),
          ],
        );
      },
    );
  }

  void _showAddMeterDialog(String propertyId) {
    showDialog(
      context: context,
      builder: (context) {
        return StatefulBuilder(
          builder: (context, setDialogState) {
            return AlertDialog(
              backgroundColor: const Color(0xFF2B2B2B),
              title: const Text('Nouveau Compteur', style: TextStyle(color: Colors.white)),
              content: SingleChildScrollView(
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    TextField(
                      controller: _meterNameController,
                      style: const TextStyle(color: Colors.white),
                      decoration: const InputDecoration(labelText: 'Nom du compteur (ex: Compteur Séjour)'),
                    ),
                    const SizedBox(height: 12),
                    Row(
                      children: [
                        const Text('Type: ', style: TextStyle(color: Colors.white)),
                        const SizedBox(width: 8),
                        ChoiceChip(
                          label: const Text('Électricité (CIE)'),
                          selected: _selectedType == MeterType.electricite,
                          selectedColor: const Color(0xFFFF8C00),
                          onSelected: (val) {
                            if (val) setDialogState(() => _selectedType = MeterType.electricite);
                          },
                        ),
                        const SizedBox(width: 8),
                        ChoiceChip(
                          label: const Text('Eau (SODECI)'),
                          selected: _selectedType == MeterType.eau,
                          selectedColor: const Color(0xFF0000FF),
                          onSelected: (val) {
                            if (val) setDialogState(() => _selectedType = MeterType.eau);
                          },
                        ),
                      ],
                    ),
                    const SizedBox(height: 12),
                    Row(
                      children: [
                        const Text('Mode: ', style: TextStyle(color: Colors.white)),
                        const SizedBox(width: 8),
                        ChoiceChip(
                          label: const Text('Classique'),
                          selected: _selectedCategory == MeterCategory.classic,
                          selectedColor: const Color(0xFFFF8C00),
                          onSelected: (val) {
                            if (val) setDialogState(() => _selectedCategory = MeterCategory.classic);
                          },
                        ),
                        const SizedBox(width: 8),
                        ChoiceChip(
                          label: const Text('Prépayé'),
                          selected: _selectedCategory == MeterCategory.prepaid,
                          selectedColor: const Color(0xFF008000),
                          onSelected: (val) {
                            if (val) setDialogState(() => _selectedCategory = MeterCategory.prepaid);
                          },
                        ),
                      ],
                    ),
                    const SizedBox(height: 12),
                    TextField(
                      controller: _serialController,
                      style: const TextStyle(color: Colors.white),
                      decoration: const InputDecoration(labelText: 'Numéro de série'),
                    ),
                    const SizedBox(height: 12),
                    if (_selectedCategory == MeterCategory.classic) ...[
                      TextField(
                        controller: _initialIndexController,
                        keyboardType: const TextInputType.numberWithOptions(decimal: true),
                        style: const TextStyle(color: Colors.white),
                        decoration: const InputDecoration(labelText: 'Index Initial'),
                      ),
                    ] else ...[
                      TextField(
                        controller: _initialBalanceController,
                        keyboardType: const TextInputType.numberWithOptions(decimal: true),
                        style: const TextStyle(color: Colors.white),
                        decoration: const InputDecoration(labelText: 'Solde Initial (kWh ou m³)'),
                      ),
                    ],
                  ],
                ),
              ),
              actions: [
                TextButton(
                  onPressed: () => Navigator.pop(context),
                  child: const Text('Annuler', style: TextStyle(color: Colors.white60)),
                ),
                ElevatedButton(
                  style: ElevatedButton.styleFrom(backgroundColor: const Color(0xFFFF8C00)),
                  onPressed: () async {
                    if (_meterNameController.text.isNotEmpty) {
                      final meterProvider = Provider.of<MeterProvider>(context, listen: false);
                      await meterProvider.addMeter(
                        propertyId: propertyId,
                        type: _selectedType,
                        category: _selectedCategory,
                        name: _meterNameController.text,
                        serialNumber: _serialController.text,
                        initialIndex: double.tryParse(_initialIndexController.text) ?? 0.0,
                        initialBalance: double.tryParse(_initialBalanceController.text) ?? 0.0,
                      );
                      _meterNameController.clear();
                      _serialController.clear();
                      _initialIndexController.clear();
                      _initialBalanceController.clear();
                      if (context.mounted) Navigator.pop(context);
                    }
                  },
                  child: const Text('Ajouter'),
                ),
              ],
            );
          },
        );
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    final propProvider = Provider.of<PropertyProvider>(context);
    final meterProvider = Provider.of<MeterProvider>(context);

    if (propProvider.isLoading) {
      return const Center(child: CircularProgressIndicator(color: Color(0xFFFF8C00)));
    }

    if (propProvider.properties.isEmpty) {
      return Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: [
            const Icon(Icons.home_work_outlined, size: 80, color: Colors.white38),
            const SizedBox(height: 16),
            const Text(
              'Aucun logement configuré',
              style: TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 8),
            const Text(
              'Ajoutez votre premier logement pour commencer',
              style: TextStyle(color: Colors.white60),
            ),
            const SizedBox(height: 24),
            ElevatedButton.icon(
              style: ElevatedButton.styleFrom(
                backgroundColor: const Color(0xFFFF8C00),
                padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 12),
              ),
              icon: const Icon(Icons.add),
              label: const Text('Ajouter un Logement'),
              onPressed: _showAddPropertyDialog,
            ),
          ],
        ),
      );
    }

    final currentProperty = propProvider.selectedProperty!;

    return SingleChildScrollView(
      padding: const EdgeInsets.all(16.0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          // Property Switcher Dropdown Header
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Expanded(
                child: Container(
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 4),
                  decoration: BoxDecoration(
                    color: const Color(0xFF2B2B2B),
                    borderRadius: BorderRadius.circular(12),
                    border: Border.all(color: Colors.white12),
                  ),
                  child: DropdownButtonHideUnderline(
                    child: DropdownButton<String>(
                      value: currentProperty.id,
                      dropdownColor: const Color(0xFF2B2B2B),
                      isExpanded: true,
                      style: const TextStyle(color: Colors.white, fontSize: 16, fontWeight: FontWeight.bold),
                      items: propProvider.properties.map((p) {
                        return DropdownMenuItem<String>(
                          value: p.id,
                          child: Text('${p.name} (${p.address})'),
                        );
                      }).toList(),
                      onChanged: (id) {
                        if (id != null) {
                          final selected = propProvider.properties.firstWhere((p) => p.id == id);
                          propProvider.selectProperty(selected);
                          meterProvider.loadMetersForProperty(selected.id);
                        }
                      },
                    ),
                  ),
                ),
              ),
              const SizedBox(width: 8),
              IconButton(
                icon: const Icon(Icons.add_location_alt_outlined, color: Color(0xFFFF8C00)),
                onPressed: _showAddPropertyDialog,
              ),
            ],
          ),

          const SizedBox(height: 20),

          // Meters Header
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              const Text(
                'Vos Compteurs',
                style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: Colors.white),
              ),
              TextButton.icon(
                icon: const Icon(Icons.add, color: Color(0xFFFF8C00)),
                label: const Text('Compteur', style: TextStyle(color: Color(0xFFFF8C00))),
                onPressed: () => _showAddMeterDialog(currentProperty.id),
              ),
            ],
          ),

          const SizedBox(height: 12),

          meterProvider.meters.isEmpty
              ? Container(
                  padding: const EdgeInsets.all(24),
                  decoration: BoxDecoration(color: const Color(0xFF2B2B2B), borderRadius: BorderRadius.circular(16)),
                  alignment: Alignment.center,
                  child: const Text('Aucun compteur configuré dans ce logement', style: TextStyle(color: Colors.white60)),
                )
              : ListView.builder(
                  shrinkWrap: true,
                  physics: const NeverScrollableScrollPhysics(),
                  itemCount: meterProvider.meters.length,
                  itemBuilder: (context, index) {
                    final meter = meterProvider.meters[index];
                    final readings = meterProvider.getReadingsForMeter(meter.id);

                    if (meter.category == MeterCategory.prepaid) {
                      final autonomy = TariffEngine.estimatePrepaidAutonomy(
                        remainingBalanceUnits: meter.currentBalance,
                        dailyAvgConsumption: meter.dailyAvgConsumption,
                      );
                      final isCritical = autonomy['status'] == 'critical';

                      return Card(
                        margin: const EdgeInsets.only(bottom: 12),
                        child: InkWell(
                          onTap: () {
                            Navigator.push(context, MaterialPageRoute(builder: (_) => MeterDetailScreen(meter: meter)));
                          },
                          borderRadius: BorderRadius.circular(16),
                          child: Padding(
                            padding: const EdgeInsets.all(16.0),
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Row(
                                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                                  children: [
                                    Row(
                                      children: [
                                        Icon(
                                          meter.type == MeterType.electricite ? Icons.bolt : Icons.water_drop,
                                          color: meter.type == MeterType.electricite ? const Color(0xFFFF8C00) : const Color(0xFF0000FF),
                                        ),
                                        const SizedBox(width: 8),
                                        Text(meter.name, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16, color: Colors.white)),
                                      ],
                                    ),
                                    Container(
                                      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                                      decoration: BoxDecoration(color: const Color(0xFF008000), borderRadius: BorderRadius.circular(8)),
                                      child: const Text('Prépayé', style: TextStyle(color: Colors.white, fontSize: 12)),
                                    ),
                                  ],
                                ),
                                const SizedBox(height: 12),
                                Row(
                                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                                  children: [
                                    Column(
                                      crossAxisAlignment: CrossAxisAlignment.start,
                                      children: [
                                        const Text('Solde Restant', style: TextStyle(color: Colors.white60, fontSize: 12)),
                                        Text(
                                          '${meter.currentBalance.toStringAsFixed(1)} ${meter.type == MeterType.electricite ? 'kWh' : 'm³'}',
                                          style: const TextStyle(color: Colors.white, fontSize: 20, fontWeight: FontWeight.bold),
                                        ),
                                      ],
                                    ),
                                    Column(
                                      crossAxisAlignment: CrossAxisAlignment.end,
                                      children: [
                                        const Text('Autonomie Estimée', style: TextStyle(color: Colors.white60, fontSize: 12)),
                                        Text(
                                          autonomy['days'] > 300 ? 'Illimité' : '~${(autonomy['days'] as double).toStringAsFixed(1)} jours',
                                          style: TextStyle(color: isCritical ? Colors.redAccent : const Color(0xFFFF8C00), fontSize: 18, fontWeight: FontWeight.bold),
                                        ),
                                      ],
                                    ),
                                  ],
                                ),
                                if (isCritical) ...[
                                  const SizedBox(height: 8),
                                  Text(autonomy['message'], style: const TextStyle(color: Colors.redAccent, fontSize: 12, fontWeight: FontWeight.bold)),
                                ],
                              ],
                            ),
                          ),
                        ),
                      );
                    } else {
                      double lastIndex = readings.isNotEmpty ? readings.first.indexValue : meter.initialIndex;
                      double lastCost = readings.isNotEmpty ? readings.first.estimatedCostFcfa : 0.0;

                      return Card(
                        margin: const EdgeInsets.only(bottom: 12),
                        child: InkWell(
                          onTap: () {
                            Navigator.push(context, MaterialPageRoute(builder: (_) => MeterDetailScreen(meter: meter)));
                          },
                          borderRadius: BorderRadius.circular(16),
                          child: Padding(
                            padding: const EdgeInsets.all(16.0),
                            child: Column(
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                Row(
                                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                                  children: [
                                    Row(
                                      children: [
                                        Icon(
                                          meter.type == MeterType.electricite ? Icons.bolt : Icons.water_drop,
                                          color: meter.type == MeterType.electricite ? const Color(0xFFFF8C00) : const Color(0xFF0000FF),
                                        ),
                                        const SizedBox(width: 8),
                                        Text(meter.name, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16, color: Colors.white)),
                                      ],
                                    ),
                                    Container(
                                      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                                      decoration: BoxDecoration(color: const Color(0xFFFF8C00), borderRadius: BorderRadius.circular(8)),
                                      child: const Text('Classique', style: TextStyle(color: Colors.white, fontSize: 12)),
                                    ),
                                  ],
                                ),
                                const SizedBox(height: 12),
                                Row(
                                  mainAxisAlignment: MainAxisAlignment.spaceBetween,
                                  children: [
                                    Column(
                                      crossAxisAlignment: CrossAxisAlignment.start,
                                      children: [
                                        const Text('Dernier Index', style: TextStyle(color: Colors.white60, fontSize: 12)),
                                        Text(
                                          '$lastIndex ${meter.type == MeterType.electricite ? 'kWh' : 'm³'}',
                                          style: const TextStyle(color: Colors.white, fontSize: 18, fontWeight: FontWeight.bold),
                                        ),
                                      ],
                                    ),
                                    Column(
                                      crossAxisAlignment: CrossAxisAlignment.end,
                                      children: [
                                        const Text('Dernière Facture Est.', style: TextStyle(color: Colors.white60, fontSize: 12)),
                                        Text(
                                          '${lastCost.toStringAsFixed(0)} FCFA',
                                          style: const TextStyle(color: Color(0xFFFF8C00), fontSize: 18, fontWeight: FontWeight.bold),
                                        ),
                                      ],
                                    ),
                                  ],
                                ),
                              ],
                            ),
                          ),
                        ),
                      );
                    }
                  },
                ),
        ],
      ),
    );
  }
}
