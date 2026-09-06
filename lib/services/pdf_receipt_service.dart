import 'package:flutter/material.dart';
import 'package:pdf/pdf.dart';
import 'package:pdf/widgets.dart' as pw;
import 'package:printing/printing.dart';
import 'package:intl/intl.dart';
import '../models/meter.dart';
import '../models/reading.dart';
import '../models/recharge.dart';
import '../models/property.dart';

class PdfReceiptService {
  static Future<void> generateAndPrintReceipt({
    required BuildContext context,
    required Property property,
    required Meter meter,
    Reading? reading,
    Recharge? recharge,
  }) async {
    final pdf = pw.Document();
    final dateFormat = DateFormat('dd/MM/yyyy HH:mm');

    pdf.addPage(
      pw.Page(
        pageFormat: PdfPageFormat.a4,
        build: (pw.Context ctx) {
          return pw.Padding(
            padding: const pw.EdgeInsets.all(24),
            child: pw.Column(
              crossAxisAlignment: pw.CrossAxisAlignment.start,
              children: [
                // Header
                pw.Row(
                  mainAxisAlignment: pw.MainAxisAlignment.spaceBetween,
                  children: [
                    pw.Column(
                      crossAxisAlignment: pw.CrossAxisAlignment.start,
                      children: [
                        pw.Text(
                          'AKS CONSO 🇨🇮',
                          style: pw.TextStyle(
                            fontSize: 24,
                            fontWeight: pw.FontWeight.bold,
                            color: PdfColors.orange800,
                          ),
                        ),
                        pw.Text(
                          'Chaque watt. Chaque goutte. Sous votre contrôle.',
                          style: const pw.TextStyle(fontSize: 10, color: PdfColors.grey700),
                        ),
                      ],
                    ),
                    pw.Column(
                      crossAxisAlignment: pw.CrossAxisAlignment.end,
                      children: [
                        pw.Text(
                          'REÇU OFFICIEL',
                          style: pw.TextStyle(fontSize: 16, fontWeight: pw.FontWeight.bold),
                        ),
                        pw.Text(
                          'Date: ${dateFormat.format(DateTime.now())}',
                          style: const pw.TextStyle(fontSize: 10),
                        ),
                      ],
                    ),
                  ],
                ),
                pw.SizedBox(height: 20),
                pw.Divider(thickness: 1.5),
                pw.SizedBox(height: 15),

                // Property & Meter Details
                pw.Container(
                  padding: const pw.EdgeInsets.all(12),
                  decoration: pw.BoxDecoration(
                    color: PdfColors.grey100,
                    borderRadius: pw.BorderRadius.circular(8),
                  ),
                  child: pw.Column(
                    crossAxisAlignment: pw.CrossAxisAlignment.start,
                    children: [
                      pw.Text('INFORMATIONS LOGEMENT & COMPTEUR', style: pw.TextStyle(fontWeight: pw.FontWeight.bold, fontSize: 12)),
                      pw.SizedBox(height: 5),
                      pw.Text('Logement: ${property.name} (${property.address})'),
                      pw.Text('Compteur: ${meter.name} - ${meter.type == MeterType.electricite ? 'Électricité (CIE)' : 'Eau (SODECI)'}'),
                      pw.Text('Numéro de série: ${meter.serialNumber}'),
                      pw.Text('Type: ${meter.category == MeterCategory.classic ? 'Classique à index' : 'Prépayé (Carte/Token)'}'),
                    ],
                  ),
                ),

                pw.SizedBox(height: 20),

                // Reading or Recharge Section
                if (reading != null) ...[
                  pw.Text('DÉTAILS DU RELEVÉ DE CONSOMMATION', style: pw.TextStyle(fontWeight: pw.FontWeight.bold, fontSize: 14)),
                  pw.SizedBox(height: 10),
                  pw.TableHelper.fromTextArray(
                    headers: ['Date', 'Index Saisi', 'Consommation (${meter.type == MeterType.electricite ? 'kWh' : 'm³'})', 'Coût Estimé FCFA'],
                    data: [
                      [
                        dateFormat.format(reading.readingDate),
                        '${reading.indexValue}',
                        '${reading.consumption}',
                        '${reading.estimatedCostFcfa.toStringAsFixed(0)} FCFA'
                      ]
                    ],
                    headerStyle: pw.TextStyle(fontWeight: pw.FontWeight.bold, color: PdfColors.white),
                    headerDecoration: const pw.BoxDecoration(color: PdfColors.orange800),
                  ),
                ],

                if (recharge != null) ...[
                  pw.Text('DÉTAILS DE LA RECHARGE PRÉPAYÉE', style: pw.TextStyle(fontWeight: pw.FontWeight.bold, fontSize: 14)),
                  pw.SizedBox(height: 10),
                  pw.TableHelper.fromTextArray(
                    headers: ['Date', 'Montant FCFA', 'Unités Achetées', 'Code Token'],
                    data: [
                      [
                        dateFormat.format(recharge.rechargeDate),
                        '${recharge.amountFcfa.toStringAsFixed(0)} FCFA',
                        '${recharge.unitsPurchased} ${meter.type == MeterType.electricite ? 'kWh' : 'm³'}',
                        recharge.token.isNotEmpty ? recharge.token : 'N/A'
                      ]
                    ],
                    headerStyle: pw.TextStyle(fontWeight: pw.FontWeight.bold, color: PdfColors.white),
                    headerDecoration: const pw.BoxDecoration(color: PdfColors.orange800),
                  ),
                ],

                pw.Spacer(),

                // Footer
                pw.Divider(),
                pw.SizedBox(height: 10),
                pw.Center(
                  child: pw.Text(
                    'A.K.S New Technology — Application AKS Conso 🇨🇮',
                    style: const pw.TextStyle(fontSize: 10, color: PdfColors.grey600),
                  ),
                ),
              ],
            ),
          );
        },
      ),
    );

    await Printing.layoutPdf(
      onLayout: (PdfPageFormat format) async => pdf.save(),
      name: 'recu_aks_conso_${DateTime.now().millisecondsSinceEpoch}.pdf',
    );
  }
}
