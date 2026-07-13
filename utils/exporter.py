import os
import json
import pandas as pd
from reportlab.platypus import Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from logger import get_logger

logger = get_logger(__name__)


def export_json(metrics, output_folder):
    filepath = os.path.join(output_folder, "metrics.json")

    with open(filepath, "w") as file:
        json.dump(metrics, file, indent=4, default=str)

    logger.info("Exported metrics JSON to %s", filepath)
    return filepath


def export_csv(df, output_folder):
    filepath = os.path.join(output_folder, "cleaned_data.csv")
    df.to_csv(filepath, index=False)
    logger.info("Exported CSV to %s", filepath)
    return filepath


def export_excel(df, output_folder):
    filepath = os.path.join(output_folder, "cleaned_data.xlsx")
    df.to_excel(filepath, index=False)
    logger.info("Exported Excel to %s", filepath)
    return filepath

def generate_pdf_report(metrics, analysis, output_folder):

    filepath = os.path.join(output_folder, "analytics_report.pdf")

    doc = SimpleDocTemplate(filepath)

    styles = getSampleStyleSheet()

    story = []

    # ---------------- Title ----------------

    story.append(
        Paragraph(
            "<font size=22><b>Document Analytics Report</b></font>",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 0.30 * inch))

    # ---------------- Dataset Summary ----------------

    story.append(
        Paragraph("<b>Dataset Summary</b>", styles["Heading2"])
    )

    summary = [

        ["Rows", analysis["rows"]],

        ["Columns", analysis["columns"]],

        ["Duplicate Rows", analysis["duplicate_rows"]]

    ]

    table = Table(summary, colWidths=[220,150])

    table.setStyle(TableStyle([

        ("BACKGROUND",(0,0),(-1,0),colors.lightgrey),

        ("GRID",(0,0),(-1,-1),1,colors.grey),

        ("BACKGROUND",(0,0),(0,-1),colors.whitesmoke),

        ("FONTNAME",(0,0),(-1,-1),"Helvetica"),

        ("BOTTOMPADDING",(0,0),(-1,-1),8)

    ]))

    story.append(table)

    story.append(Spacer(1,0.30*inch))

    # ---------------- Business Insights ----------------

    story.append(
        Paragraph("<b>Business Insights</b>", styles["Heading2"])
    )

    business_data = []

    for key, value in metrics.items():

        if key == "top_categories":
            continue

        business_data.append(
            [
                key.replace("_"," ").title(),
                str(value)
            ]
        )

    table = Table(business_data, colWidths=[220,220])

    table.setStyle(TableStyle([

        ("GRID",(0,0),(-1,-1),1,colors.grey),

        ("BACKGROUND",(0,0),(0,-1),colors.whitesmoke),

        ("BOTTOMPADDING",(0,0),(-1,-1),8)

    ]))

    story.append(table)

    story.append(Spacer(1,0.30*inch))

    # ---------------- Top Categories ----------------

    story.append(
        Paragraph("<b>Top Categories</b>", styles["Heading2"])
    )

    category_table = [["Category","Count"]]

    for category,count in metrics["top_categories"].items():

        category_table.append([category,str(count)])

    table = Table(category_table,colWidths=[280,120])

    table.setStyle(TableStyle([

        ("BACKGROUND",(0,0),(-1,0),colors.darkgrey),

        ("TEXTCOLOR",(0,0),(-1,0),colors.white),

        ("GRID",(0,0),(-1,-1),1,colors.grey),

        ("BOTTOMPADDING",(0,0),(-1,-1),8)

    ]))

    story.append(table)

    doc.build(story)

    logger.info("PDF report generated : %s",filepath)

    return filepath