import 'package:flutter/material.dart';
import '../models/meter.dart';
import '../providers/meter_provider.dart';
import '../services/tariff_engine.dart';
import '../services/pdf_receipt_service.dart';
import '../providers/property_provider.dart';
import 'package:provider/provider.dart';

class MeterDetailScreen extends StatefulWidget {
  final Meter meter;
  const MeterDetailScreen({super.key, required this.meter});

  @override
  State<MeterDetailScreen> createState() => _MeterDetailScreenState();
}

class _MeterDetailScreenState extends State<MeterDetailScreen> with SingleTickerProviderStateMixin {
  late TabController _tabController;
  final _indexController = TextEditingController();
  final _amountController = TextEditingController();
  final _unitsController = TextEditingController();
  final _tokenController = TextEditingController();
  final _subMeterNameController = TextEditingController();
  final _tenantController = TextEditingController();
  final _percentageController = TextEditingController();
  final _subMeterInitialIndexController = TextEditingController();

  @override
  void initState() {
    super.initState();
    _tabController = TabController(length: 3, vsync: this);
  }

  @override
  void dispose() {
    _tabController.dispose();
    _indexController.dispose();
    _amountController.dispose();
    _unitsController.dispose();
    _tokenController.dispose();
    _subMeterNameController.dispose();
    _tenantController.dispose();
    _percentageController.dispose();
    _subMeterInitialIndexController.dispose();
    super.dispose();
  }

  void _showAddReadingDialog() {
    showDialog(
      context: context,
      builder: (context) {
        return AlertDialog(
          backgroundColor: const Color(0xFF2B2B2B),
          title: Text('Nouveau Relevé - ${widget.meter.name}', style: const TextStyle(color: Colors.white)),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              TextField(
                controller: _indexController,
                keyboardType: const TextInputType.numberWithOptions(decimal: true),
                style: const TextStyle(color: Colors.white),
                decoration: InputDecoration(
                  labelText: widget.meter.type == MeterType.electricite ? 'Nouvel Index (kWh)' : 'Nouvel Index (m³)',
                ),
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
                final indexVal = double.tryParse(_indexController.text);
                if (indexVal != null) {
                  final meterProvider = Provider.of<MeterProvider>(context, listen: false);
                  await meterProvider.addReading(meter: widget.meter, newIndex: indexVal);
                  _indexController.clear();
                  if (context.mounted) Navigator.pop(context);
                }
              },
              child: const Text('Enregistrer'),
            ),
          ],
        );
      },
    );
  }

  void _showAddRechargeDialog() {
    showDialog(
      context: context,
      builder: (context) {
        return AlertDialog(
          backgroundColor: const Color(0xFF2B2B2B),
          title: Text('Nouvelle Recharge - ${widget.meter.name}', style: const TextStyle(color: Colors.white)),
          content: SingleChildScrollView(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                TextField(
                  controller: _amountController,
                  keyboardType: const TextInputType.numberWithOptions(decimal: true),
                  style: const TextStyle(color: Colors.white),
                  decoration: const InputDecoration(labelText: 'Montant (FCFA)'),
                ),
                const SizedBox(height: 12),
                TextField(
                  controller: _unitsController,
                  keyboardType: const TextInputType.numberWithOptions(decimal: true),
                  style: const TextStyle(color: Colors.white),
                  decoration: InputDecoration(
                    labelText: widget.meter.type == MeterType.electricite ? 'Unités (kWh)' : 'Unités (m³)',
                  ),
                ),
                const SizedBox(height: 12),
                TextField(
                  controller: _tokenController,
                  style: const TextStyle(color: Colors.white),
                  decoration: const InputDecoration(labelText: 'Code Token (20 chiffres)'),
                ),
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
                final amount = double.tryParse(_amountController.text);
                final units = double.tryParse(_unitsController.text);
                if (amount != null && units != null) {
                  final meterProvider = Provider.of<MeterProvider>(context, listen: false);
                  await meterProvider.addRecharge(
                    meter: widget.meter,
                    amountFcfa: amount,
                    unitsPurchased: units,
                    token: _tokenController.text,
                  );
                  _amountController.clear();
                  _unitsController.clear();
                  _tokenController.clear();
                  if (context.mounted) Navigator.pop(context);
                }
              },
              child: const Text('Recharger'),
            ),
          ],
        );
      },
    );
  }

  void _showAddSubMeterDialog() {
    showDialog(
      context: context,
      builder: (context) {
        return AlertDialog(
          backgroundColor: const Color(0xFF2B2B2B),
          title: const Text('Ajouter un sous-compteur', style: TextStyle(color: Colors.white)),
          content: SingleChildScrollView(
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                TextField(
                  controller: _subMeterNameController,
                  style: const TextStyle(color: Colors.white),
                  decoration: const InputDecoration(labelText: 'Nom du sous-compteur'),
                ),
                const SizedBox(height: 12),
                TextField(
                  controller: _tenantController,
                  style: const TextStyle(color: Colors.white),
                  decoration: const InputDecoration(labelText: 'Nom de l\'occupant / Locataire'),
                ),
                const SizedBox(height: 12),
                TextField(
                  controller: _percentageController,
                  keyboardType: const TextInputType.numberWithOptions(decimal: true),
                  style: const TextStyle(color: Colors.white),
                  decoration: const InputDecoration(labelText: 'Part de répartition (%) [Optionnel]'),
                ),
                const SizedBox(height: 12),
                TextField(
                  controller: _subMeterInitialIndexController,
                  keyboardType: const TextInputType.numberWithOptions(decimal: true),
                  style: const TextStyle(color: Colors.white),
                  decoration: const InputDecoration(labelText: 'Index initial'),
                ),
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
                if (_subMeterNameController.text.isNotEmpty) {
                  final meterProvider = Provider.of<MeterProvider>(context, listen: false);
                  await meterProvider.addSubMeter(
                    parentMeterId: widget.meter.id,
                    propertyId: widget.meter.propertyId,
                    name: _subMeterNameController.text,
                    tenantName: _tenantController.text,
                    percentageShare: double.tryParse(_percentageController.text) ?? 0.0,
                    initialIndex: double.tryParse(_subMeterInitialIndexController.text) ?? 0.0,
                  );
                  _subMeterNameController.clear();
                  _tenantController.clear();
                  _percentageController.clear();
                  _subMeterInitialIndexController.clear();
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

  @override
  Widget build(BuildContext context) {
    final meterProvider = Provider.of<MeterProvider>(context);
    final propertyProvider = Provider.of<PropertyProvider>(context);

    final readings = meterProvider.getReadingsForMeter(widget.meter.id);
    final recharges = meterProvider.getRechargesForMeter(widget.meter.id);
    final subMeters = meterProvider.getSubMetersForMeter(widget.meter.id);

    return Scaffold(
      appBar: AppBar(
        title: Text(widget.meter.name),
        bottom: TabBar(
          controller: _tabController,
          indicatorColor: const Color(0xFFFF8C00),
          labelColor: const Color(0xFFFF8C00),
          unselectedLabelColor: Colors.white70,
          tabs: const [
            Tab(icon: Icon(Icons.history), text: 'Relevés'),
            Tab(icon: Icon(Icons.payment), text: 'Recharges'),
            Tab(icon: Icon(Icons.alt_route), text: 'Sous-compteurs'),
          ],
        ),
      ),
      body: TabBarView(
        controller: _tabController,
        children: [
          // Tab 1: Readings
          readings.isEmpty
              ? const Center(child: Text('Aucun relevé d\'index enregistré', style: TextStyle(color: Colors.white70)))
              : ListView.builder(
                  padding: const EdgeInsets.all(16),
                  itemCount: readings.length,
                  itemBuilder: (context, index) {
                    final r = readings[index];
                    return Card(
                      margin: const EdgeInsets.only(bottom: 12),
                      child: ListTile(
                        title: Text('Index: ${r.indexValue} (${r.consumption} ${widget.meter.type == MeterType.electricite ? 'kWh' : 'm³'})'),
                        subtitle: Text('Coût estimé: ${r.estimatedCostFcfa.toStringAsFixed(0)} FCFA\nDate: ${r.readingDate.toString().split('.')[0]}'),
                        trailing: IconButton(
                          icon: const Icon(Icons.picture_as_pdf, color: Color(0xFFFF8C00)),
                          onPressed: () {
                            if (propertyProvider.selectedProperty != null) {
                              PdfReceiptService.generateAndPrintReceipt(
                                context: context,
                                property: propertyProvider.selectedProperty!,
                                meter: widget.meter,
                                reading: r,
                              );
                            }
                          },
                        ),
                      ),
                    );
                  },
                ),

          // Tab 2: Recharges
          recharges.isEmpty
              ? const Center(child: Text('Aucune recharge enregistrée', style: TextStyle(color: Colors.white70)))
              : ListView.builder(
                  padding: const EdgeInsets.all(16),
                  itemCount: recharges.length,
                  itemBuilder: (context, index) {
                    final rc = recharges[index];
                    return Card(
                      margin: const EdgeInsets.only(bottom: 12),
                      child: ListTile(
                        title: Text('Recharge: ${rc.amountFcfa.toStringAsFixed(0)} FCFA'),
                        subtitle: Text('Unités: ${rc.unitsPurchased} ${widget.meter.type == MeterType.electricite ? 'kWh' : 'm³'}\nToken: ${rc.token.isNotEmpty ? rc.token : "N/A"}'),
                        trailing: IconButton(
                          icon: const Icon(Icons.picture_as_pdf, color: Color(0xFFFF8C00)),
                          onPressed: () {
                            if (propertyProvider.selectedProperty != null) {
                              PdfReceiptService.generateAndPrintReceipt(
                                context: context,
                                property: propertyProvider.selectedProperty!,
                                meter: widget.meter,
                                recharge: rc,
                              );
                            }
                          },
                        ),
                      ),
                    );
                  },
                ),

          // Tab 3: Sub-meters
          subMeters.isEmpty
              ? const Center(child: Text('Aucun sous-compteur associé', style: TextStyle(color: Colors.white70)))
              : ListView.builder(
                  padding: const EdgeInsets.all(16),
                  itemCount: subMeters.length,
                  itemBuilder: (context, index) {
                    final sm = subMeters[index];
                    double lastParentCost = readings.isNotEmpty ? readings.first.estimatedCostFcfa : 0.0;
                    double lastParentConsumption = readings.isNotEmpty ? readings.first.consumption : 0.0;
                    double subMeterConsumption = sm.currentIndex - sm.initialIndex;
                    double shareFcfa = TariffEngine.calculateSubMeterShare(
                      parentConsumption: lastParentConsumption,
                      parentCost: lastParentCost,
                      subMeterConsumption: subMeterConsumption,
                      percentageShare: sm.percentageShare,
                    );

                    return Card(
                      margin: const EdgeInsets.only(bottom: 12),
                      child: ListTile(
                        title: Text('${sm.name} (${sm.tenantName})'),
                        subtitle: Text('Part: ${sm.percentageShare > 0 ? '${sm.percentageShare}%' : 'Calculé au prorata'}\nIndex actuel: ${sm.currentIndex}\nPart estimée: ${shareFcfa.toStringAsFixed(0)} FCFA'),
                      ),
                    );
                  },
                ),
        ],
      ),
      bottomNavigationBar: SafeArea(
        child: Padding(
          padding: const EdgeInsets.all(16.0),
          child: Row(
            children: [
              if (widget.meter.category == MeterCategory.classic) ...[
                Expanded(
                  child: ElevatedButton.icon(
                    style: ElevatedButton.styleFrom(backgroundColor: const Color(0xFFFF8C00), padding: const EdgeInsets.symmetric(vertical: 14)),
                    icon: const Icon(Icons.add_a_photo_outlined),
                    label: const Text('Nouveau Relevé'),
                    onPressed: _showAddReadingDialog,
                  ),
                ),
              ] else ...[
                Expanded(
                  child: ElevatedButton.icon(
                    style: ElevatedButton.styleFrom(backgroundColor: const Color(0xFF008000), padding: const EdgeInsets.symmetric(vertical: 14)),
                    icon: const Icon(Icons.flash_on),
                    label: const Text('Recharger'),
                    onPressed: _showAddRechargeDialog,
                  ),
                ),
              ],
              const SizedBox(width: 12),
              ElevatedButton.icon(
                style: ElevatedButton.styleFrom(backgroundColor: const Color(0xFF2B2B2B), padding: const EdgeInsets.symmetric(vertical: 14, horizontal: 16)),
                icon: const Icon(Icons.alt_route, color: Color(0xFFFF8C00)),
                label: const Text('Sous-compteur', style: TextStyle(color: Colors.white)),
                onPressed: _showAddSubMeterDialog,
              ),
            ],
          ),
        ),
      ),
    );
  }
}
