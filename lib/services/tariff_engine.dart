import '../models/meter.dart';

class TariffResult {
  final double baseAmountFcfa;
  final double taxesFcfa;
  final double primeFixeFcfa;
  final double totalAmountFcfa;
  final Map<String, double> trancheBreakdown;

  TariffResult({
    required this.baseAmountFcfa,
    required this.taxesFcfa,
    required this.primeFixeFcfa,
    required this.totalAmountFcfa,
    required this.trancheBreakdown,
  });
}

class TariffEngine {
  /// Calculate cost for Electricity (CIE) or Water (SODECI) based on consumption units (kWh or m3)
  static TariffResult calculateCost({
    required MeterType type,
    required double consumption,
    double customRate = 0.0,
  }) {
    if (consumption <= 0) {
      return TariffResult(
        baseAmountFcfa: 0,
        taxesFcfa: 0,
        primeFixeFcfa: 0,
        totalAmountFcfa: 0,
        trancheBreakdown: {},
      );
    }

    // If custom rate is provided, use direct rate
    if (customRate > 0) {
      final base = consumption * customRate;
      return TariffResult(
        baseAmountFcfa: base,
        taxesFcfa: 0,
        primeFixeFcfa: 0,
        totalAmountFcfa: base,
        trancheBreakdown: {'Tarif Personnalisé': base},
      );
    }

    if (type == MeterType.electricite) {
      return _calculateElectriciteCIE(consumption);
    } else {
      return _calculateEauSODECI(consumption);
    }
  }

  /// CIE (Electricity) Tranche Calculation
  /// Tranche 1 (0-80 kWh): ~36.33 FCFA/kWh
  /// Tranche 2 (81-200 kWh): ~68.96 FCFA/kWh
  /// Tranche 3 (>200 kWh): ~98.81 FCFA/kWh
  /// Prime fixe: ~1000 FCFA
  /// Taxes (TVA 18% on T2/T3 & prime, Taxe Municipale): ~15% total tax factor
  static TariffResult _calculateElectriciteCIE(double kWh) {
    double base = 0.0;
    Map<String, double> breakdown = {};

    double t1Price = 36.33;
    double t2Price = 68.96;
    double t3Price = 98.81;

    double remaining = kWh;

    // Tranche 1
    double t1Kwh = remaining > 80 ? 80 : remaining;
    double t1Cost = t1Kwh * t1Price;
    base += t1Cost;
    breakdown['Tranche Sociale (0-80 kWh)'] = t1Cost;
    remaining -= t1Kwh;

    // Tranche 2
    if (remaining > 0) {
      double t2Kwh = remaining > 120 ? 120 : remaining; // 81 to 200 is 120 kWh span
      double t2Cost = t2Kwh * t2Price;
      base += t2Cost;
      breakdown['Tranche Nationale (81-200 kWh)'] = t2Cost;
      remaining -= t2Kwh;
    }

    // Tranche 3
    if (remaining > 0) {
      double t3Cost = remaining * t3Price;
      base += t3Cost;
      breakdown['Tranche Supérieure (>200 kWh)'] = t3Cost;
    }

    double primeFixe = 1000.0;
    // VAT (18%) applies to usage above social tranche + prime fixe
    double taxableAmount = (base - t1Cost) + primeFixe;
    double vat = taxableAmount > 0 ? taxableAmount * 0.18 : 0.0;
    double municipalTax = kWh * 2.5; // municipal tax approx 2.5 FCFA/kWh
    double taxes = vat + municipalTax;

    double total = base + primeFixe + taxes;

    return TariffResult(
      baseAmountFcfa: base,
      taxesFcfa: taxes,
      primeFixeFcfa: primeFixe,
      totalAmountFcfa: total,
      trancheBreakdown: breakdown,
    );
  }

  /// SODECI (Water) Tranche Calculation
  /// Tranche 1 Sociale (0-18 m3): ~206 FCFA/m3
  /// Tranche 2 Nationale (19-30 m3): ~481 FCFA/m3
  /// Tranche 3 Supérieure (>30 m3): ~825 FCFA/m3
  /// Prime fixe / Location compteur: ~1100 FCFA
  /// Taxe Assainissement / Redevance: ~80 FCFA/m3
  static TariffResult _calculateEauSODECI(double m3) {
    double base = 0.0;
    Map<String, double> breakdown = {};

    double t1Price = 206.0;
    double t2Price = 481.0;
    double t3Price = 825.0;

    double remaining = m3;

    // Tranche 1
    double t1M3 = remaining > 18 ? 18 : remaining;
    double t1Cost = t1M3 * t1Price;
    base += t1Cost;
    breakdown['Tranche Sociale (0-18 m³)'] = t1Cost;
    remaining -= t1M3;

    // Tranche 2
    if (remaining > 0) {
      double t2M3 = remaining > 12 ? 12 : remaining; // 19 to 30 is 12 m3 span
      double t2Cost = t2M3 * t2Price;
      base += t2Cost;
      breakdown['Tranche Nationale (19-30 m³)'] = t2Cost;
      remaining -= t2M3;
    }

    // Tranche 3
    if (remaining > 0) {
      double t3Cost = remaining * t3Price;
      base += t3Cost;
      breakdown['Tranche Supérieure (>30 m³)'] = t3Cost;
    }

    double primeFixe = 1100.0;
    double redevanceAssainissement = m3 * 80.0;
    double vat = (base - t1Cost) > 0 ? (base - t1Cost + primeFixe) * 0.18 : 0.0;
    double taxes = redevanceAssainissement + vat;

    double total = base + primeFixe + taxes;

    return TariffResult(
      baseAmountFcfa: base,
      taxesFcfa: taxes,
      primeFixeFcfa: primeFixe,
      totalAmountFcfa: total,
      trancheBreakdown: breakdown,
    );
  }

  /// Calculate Sub-meter breakdown share
  /// If percentage based: percentageShare * parentCost
  /// If index based: (subMeterConsumption / parentConsumption) * parentCost
  static double calculateSubMeterShare({
    required double parentConsumption,
    required double parentCost,
    required double subMeterConsumption,
    double percentageShare = 0.0,
  }) {
    if (percentageShare > 0) {
      return (percentageShare / 100.0) * parentCost;
    }
    if (parentConsumption <= 0 || subMeterConsumption <= 0) return 0.0;
    return (subMeterConsumption / parentConsumption) * parentCost;
  }

  /// Estimate Prepaid Autonomy in Days
  /// Returns autonomy days and status (low, critical, ok)
  static Map<String, dynamic> estimatePrepaidAutonomy({
    required double remainingBalanceUnits, // remaining kWh or m3
    required double dailyAvgConsumption, // units consumed per day
  }) {
    if (dailyAvgConsumption <= 0) {
      return {
        'days': 999.0,
        'status': 'unknown',
        'message': 'Consommation moyenne non encore établie',
      };
    }

    double days = remainingBalanceUnits / dailyAvgConsumption;
    String status = 'ok';
    String message = 'Solde suffisant';

    if (days <= 2) {
      status = 'critical';
      message = 'Alerte critique: Recharger immédiatement !';
    } else if (days <= 5) {
      status = 'low';
      message = 'Alerte: Solde faible (moins de 5 jours d\'autonomie)';
    }

    return {
      'days': days,
      'status': status,
      'message': message,
    };
  }
}
