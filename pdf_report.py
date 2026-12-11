from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from datetime import datetime


def create_pdf_report(result, hashed_password, breach_status):

    filename = "Password_Security_Report.pdf"

    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        rightMargin=50,
        leftMargin=50,
        topMargin=50,
        bottomMargin=50
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Heading1"],
        alignment=TA_CENTER,
        fontSize=22,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        "SubtitleStyle",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=10,
        spaceAfter=20
    )

    section_style = ParagraphStyle(
        "SectionStyle",
        parent=styles["Heading2"],
        fontSize=14,
        spaceBefore=15,
        spaceAfter=8
    )

    normal_style = ParagraphStyle(
        "NormalStyle",
        parent=styles["Normal"],
        fontSize=10,
        leading=15
    )

    elements = []

    # Title
    elements.append(
        Paragraph("🔐 PASSWORD SECURITY REPORT", title_style)
    )

    elements.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            subtitle_style
        )
    )

    # Analysis Section
    elements.append(
        Paragraph("📊 PASSWORD ANALYSIS", section_style)
    )

    analysis_data = [
        ["Security Check", "Result"],
        ["Password Length", str(result["length"])],
        ["Uppercase", "Yes" if result["has_upper"] else "No"],
        ["Lowercase", "Yes" if result["has_lower"] else "No"],
        ["Numbers", "Yes" if result["has_digit"] else "No"],
        ["Special Characters", "Yes" if result["has_special"] else "No"],
        ["Security Score", f"{result['score']}/5"]
    ]

    analysis_table = Table(
        analysis_data,
        colWidths=[250, 200]
    )

    analysis_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F2937")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
        ])
    )

    elements.append(analysis_table)
    elements.append(Spacer(1, 15))

    # Password Strength
    if result["score"] == 5:
        strength = "STRONG"
    elif result["score"] >= 3:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    elements.append(
        Paragraph("💪 PASSWORD STRENGTH", section_style)
    )

    elements.append(
        Paragraph(
            f"<b>{strength}</b> — Score: {result['score']}/5",
            normal_style
        )
    )

    # Breach Check
    elements.append(
        Paragraph("🚨 BREACH CHECK", section_style)
    )

    elements.append(
        Paragraph(
            f"<b>{breach_status}</b>",
            normal_style
        )
    )

    # Final Security Status
    if breach_status.lower().startswith("found"):
        final_status = "COMPROMISED"
    elif result["score"] <= 2:
        final_status = "HIGH RISK"
    elif result["score"] <= 4:
        final_status = "RISKY"
    else:
        final_status = "SAFE"

    elements.append(
        Paragraph("🛡️ FINAL SECURITY STATUS", section_style)
    )

    elements.append(
        Paragraph(
            f"<b>{final_status}</b>",
            normal_style
        )
    )

    # Recommendations
    elements.append(
        Paragraph("💡 SECURITY RECOMMENDATIONS", section_style)
    )

    recommendations = []

    if result["length"] < 8:
        recommendations.append(
            "Use at least 8 characters."
        )

    if not result["has_upper"]:
        recommendations.append(
            "Add at least one uppercase letter."
        )

    if not result["has_lower"]:
        recommendations.append(
            "Add at least one lowercase letter."
        )

    if not result["has_digit"]:
        recommendations.append(
            "Add at least one number."
        )

    if not result["has_special"]:
        recommendations.append(
            "Add at least one special character."
        )

    if breach_status.lower().startswith("found"):
        recommendations.append(
            "Do not use this password because it has appeared in known breaches."
        )

    if not recommendations:
        recommendations.append(
            "Password follows all basic security rules."
        )

    for recommendation in recommendations:
        elements.append(
            Paragraph(
                f"• {recommendation}",
                normal_style
            )
        )

    # Hash
    elements.append(
        Paragraph("🔒 PASSWORD HASH", section_style)
    )

    elements.append(
        Paragraph(
            f"SHA-256: {hashed_password}",
            normal_style
        )
    )

    # Footer
    elements.append(Spacer(1, 25))

    elements.append(
        Paragraph(
            "<i>This report is generated by Password Security Analyzer. "
            "A strong score does not guarantee complete security.</i>",
            subtitle_style
        )
    )

    doc.build(elements)

    return filename