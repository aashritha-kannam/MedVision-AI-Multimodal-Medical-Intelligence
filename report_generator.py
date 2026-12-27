
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(report):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "MedVision AI 4.0",
            styles["Title"]
        )
    )

    elements.append(
        Paragraph(
            "Multimodal Information Report",
            styles["Heading2"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Generated: " + str(report["timestamp"]),
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    rows = [
        ["Category", "Information"],
        ["Project", report["project"]],
        [
            "Processing Mode",
            report["integration"]["processing_mode"]
        ],
        [
            "Image Available",
            str(report["integration"]["image_available"])
        ],
        [
            "Text Available",
            str(report["integration"]["text_available"])
        ]
    ]

    image = report.get("image_analysis")

    if image:

        rows.extend([
            ["Image Width", str(image["width"])],
            ["Image Height", str(image["height"])],
            ["Image Format", str(image["format"])],
            ["Brightness", str(image["brightness"])],
            ["Contrast", str(image["contrast"])]
        ])

    text = report.get("text_analysis")

    if text:

        rows.extend([
            ["Word Count", str(text["word_count"])],
            ["Sentence Count", str(text["sentence_count"])],
            ["Character Count", str(text["character_count"])]
        ])

    table = Table(
        rows,
        colWidths=[170, 280]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#145DA0")),
            ("TEXTCOLOR", (0, 0), (-1, 0),
             colors.white),
            ("GRID", (0, 0), (-1, -1),
             0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ])
    )

    elements.append(table)

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            report["disclaimer"],
            styles["Italic"]
        )
    )

    document.build(elements)

    buffer.seek(0)

    return buffer.getvalue()
