import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:fl_chart/fl_chart.dart';
import '../providers/meter_provider.dart';
import '../providers/property_provider.dart';
import '../models/meter.dart';

class AnalyticsScreen extends StatelessWidget {
  const AnalyticsScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final meterProvider = Provider.of<MeterProvider>(context);
    final propertyProvider = Provider.of<PropertyProvider>(context);

    if (propertyProvider.selectedProperty == null) {
      return const Center(child: Text('Veuillez sélectionner un logement', style: TextStyle(color: Colors.white70)));
    }

    final meters = meterProvider.meters;
    if (meters.isEmpty) {
      return const Center(child: Text('Aucun compteur disponible pour ce logement', style: TextStyle(color: Colors.white70)));
    }

    return SingleChildScrollView(
      padding: const EdgeInsets.all(16.0),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text(
            'Statistiques & Consommation',
            style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: Colors.white),
          ),
          const SizedBox(height: 16),

          ...meters.map((meter) {
            final readings = meterProvider.getReadingsForMeter(meter.id);
            if (readings.isEmpty) {
              return Card(
                margin: const EdgeInsets.only(bottom: 16),
                child: Padding(
                  padding: const EdgeInsets.all(16.0),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(meter.name, style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16, color: Color(0xFFFF8C00))),
                      const SizedBox(height: 8),
                      const Text('Données insuffisantes pour afficher le graphique', style: TextStyle(color: Colors.white60)),
                    ],
                  ),
                ),
              );
            }

            final spotData = readings.take(6).toList().reversed.toList();

            return Card(
              margin: const EdgeInsets.only(bottom: 16),
              child: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      '${meter.name} (${meter.type == MeterType.electricite ? 'Électricité' : 'Eau'})',
                      style: const TextStyle(fontWeight: FontWeight.bold, fontSize: 16, color: Color(0xFFFF8C00)),
                    ),
                    const SizedBox(height: 12),
                    SizedBox(
                      height: 180,
                      child: LineChart(
                        LineChartData(
                          gridData: const FlGridData(show: false),
                          titlesData: const FlTitlesData(
                            leftTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
                            topTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
                            rightTitles: AxisTitles(sideTitles: SideTitles(showTitles: false)),
                            bottomTitles: AxisTitles(sideTitles: SideTitles(showTitles: true)),
                          ),
                          borderData: FlBorderData(show: false),
                          lineBarsData: [
                            LineChartBarData(
                              spots: spotData.asMap().entries.map((e) => FlSpot(e.key.toDouble(), e.value.consumption)).toList(),
                              isCurved: true,
                              color: meter.type == MeterType.electricite ? const Color(0xFFFF8C00) : const Color(0xFF0000FF),
                              barWidth: 3,
                              dotData: const FlDotData(show: true),
                            ),
                          ],
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            );
          }),
        ],
      ),
    );
  }
}
