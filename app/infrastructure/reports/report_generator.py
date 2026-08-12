# -*- coding: utf-8 -*-
# Copyright © 2026 AKS ONE CI. All rights reserved.
# Licensed under the Apache License 2.0.

import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from app.core.logger import logger

class ReportGenerator:
    """
    Handles generation of standardized intervention, audit and system diagnostic reports
    in PDF, HTML, and CSV formats. Strict: No sensitive data/secrets included.
    """
    @classmethod
    def generate_pdf_intervention_report(cls, filepath: str, data: dict) -> bool:
        """
        Generates a professional PDF intervention receipt using ReportLab.
        """
        logger.info(f"Generating PDF intervention report at {filepath}")
        try:
            doc = SimpleDocTemplate(filepath, pagesize=letter)
            styles = getSampleStyleSheet()
            story = []

            # Custom styles
            title_style = ParagraphStyle(
                'ReportTitle',
                parent=styles['Heading1'],
                fontSize=22,
                textColor=colors.HexColor('#FF8C00'), # AKS Orange
                spaceAfter=15,
                alignment=1 # Center
            )
            h2_style = ParagraphStyle(
                'SectionHeading',
                parent=styles['Heading2'],
                fontSize=14,
                textColor=colors.HexColor('#FF0000'), # AKS Red
                spaceBefore=10,
                spaceAfter=10
            )
            body_style = styles['Normal']

            # Title
            story.append(Paragraph("A.K.S ULTIMATE BOX — RAPPORT D'INTERVENTION", title_style))
            story.append(Paragraph("<i>Union, Discipline, Travail</i>", styles['Italic']))
            story.append(Spacer(1, 15))

            # Details
            ref = data.get("reference", "N/A")
            client = data.get("client_name", "N/A")
            device = data.get("device_model", "N/A")
            work = data.get("work_done", "N/A")
            cost = data.get("cost", 0.0)
            status = data.get("status", "N/A")

            story.append(Paragraph("DÉTAILS COMPLETS :", h2_style))

            table_data = [
                ["Référence :", ref],
                ["Client :", client],
                ["Appareil :", device],
                ["Travaux effectués :", work],
                ["Coût de l'intervention :", f"{cost} FCFA"],
                ["Statut :", status]
            ]

            t = Table(table_data, colWidths=[150, 300])
            t.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (0,-1), colors.HexColor('#EAEAEA')),
                ('TEXTCOLOR', (0,0), (-1,-1), colors.HexColor('#333333')),
                ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                ('BOTTOMPADDING', (0,0), (-1,-1), 8),
                ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
            ]))
            story.append(t)
            story.append(Spacer(1, 20))

            # Footer
            story.append(Paragraph("Copyright © 2026 AKS ONE CI. Tous droits réservés.", styles['Italic']))

            doc.build(story)
            logger.info("PDF intervention report built successfully.")
            return True
        except Exception as e:
            logger.error(f"Failed to build PDF report: {e}")
            return False

    @classmethod
    def generate_csv_export(cls, filepath: str, headers: list, rows: list) -> bool:
        """
        Exports records safely to standard tabular CSV files.
        """
        import csv
        logger.info(f"Generating CSV export at {filepath}")
        try:
            with open(filepath, "w", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(headers)
                writer.writerows(rows)
            return True
        except Exception as e:
            logger.error(f"Failed to generate CSV: {e}")
            return False
