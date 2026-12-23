"""Build fictional transcript + work-experience source documents for the live demo."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

OUT = Path(__file__).parent / "sample_uploads"
OUT.mkdir(exist_ok=True)

CANDIDATES = [
    {
        "file": "Kavya_Srinivasan_Transcript_and_Work_Experience.pdf",
        "name": "Kavya Srinivasan",
        "city": "Bengaluru, Karnataka",
        "email": "kavya.srinivasan.demo@example.com",
        "degree": "Bachelor of Commerce (Finance)",
        "institution": "South Peninsula College (fictional)",
        "years": "2019-2022",
        "cgpa": "8.1 / 10.0",
        "courses": [
            ("Financial Accounting", "6", "A"),
            ("Cost and Management Accounting", "6", "A-"),
            ("Business Statistics", "5", "B+"),
            ("Corporate Finance", "6", "A-"),
            ("Business Communication", "4", "A"),
        ],
        "role": "Accounts Executive",
        "company": "Deccan Cloud Services (fictional)",
        "dates": "July 2022 - Present",
        "work": [
            "Reconcile monthly vendor statements and investigate invoice discrepancies for a portfolio of about 120 active vendors.",
            "Prepare payment trackers and month-end summaries for the finance lead using Excel and the company accounting system.",
            "Standardized an invoice follow-up checklist; the team reported 12% fewer invoices more than 30 days overdue over two quarters.",
            "Coordinate with procurement and operations to resolve missing purchase-order and tax-document details.",
        ],
        "skills": "Excel (pivot tables, lookups), Tally Prime, accounts payable, bank reconciliation, GST invoice checks, reporting",
        "project": "Final-year project: compared working-capital cycles across three fictional retail business case studies and presented recommendations to a faculty panel.",
    },
    {
        "file": "Ishaan_Chatterjee_Transcript_and_Work_Experience.pdf",
        "name": "Ishaan Chatterjee",
        "city": "Kolkata, West Bengal",
        "email": "ishaan.chatterjee.demo@example.com",
        "degree": "Bachelor of Science in Computer Science",
        "institution": "Eastern Lakes Institute (fictional)",
        "years": "2018-2021",
        "cgpa": "8.4 / 10.0",
        "courses": [
            ("Data Structures", "6", "A"),
            ("Database Systems", "6", "A-"),
            ("Software Engineering", "5", "A"),
            ("Operating Systems", "6", "B+"),
            ("Statistics for Computing", "4", "A-"),
        ],
        "role": "Quality Assurance Associate",
        "company": "Oriole Fintech Labs (fictional)",
        "dates": "August 2021 - Present",
        "work": [
            "Create and maintain functional test cases for web-based payment and account-management features.",
            "Automate recurring regression checks using Java and Selenium; run API checks with Postman and document defects in Jira.",
            "Partner with four developers and a product analyst during two-week delivery cycles, including release-readiness reviews.",
            "After a focused regression suite was introduced, the team recorded 28% fewer escaped defects across two releases.",
        ],
        "skills": "Java, Selenium, Postman, REST API testing, Jira, SQL basics, regression testing, defect reporting",
        "project": "College project: built a Java inventory tracker backed by SQLite and wrote test cases for stock updates, user access, and report generation.",
    },
]


def build(candidate: dict) -> Path:
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Banner", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=colors.HexColor("#A23B35"), spaceAfter=8))
    styles.add(ParagraphStyle(name="CandidateTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=19, leading=23, textColor=colors.HexColor("#193B4C"), alignment=TA_LEFT, spaceAfter=4))
    styles.add(ParagraphStyle(name="Section", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=10.5, leading=13, textColor=colors.HexColor("#147D78"), spaceBefore=11, spaceAfter=5))
    styles.add(ParagraphStyle(name="BodySmall", parent=styles["BodyText"], fontSize=9, leading=13, textColor=colors.HexColor("#3F4D59"), spaceAfter=5))
    styles.add(ParagraphStyle(name="Fine", parent=styles["BodyText"], fontSize=8, leading=10, textColor=colors.HexColor("#687681"), spaceAfter=3))
    story = [
        Paragraph("SYNTHETIC DEMO DATA - NOT AN OFFICIAL TRANSCRIPT", styles["Banner"]),
        Paragraph(candidate["name"], styles["CandidateTitle"]),
        Paragraph(f"{candidate['city']} | {candidate['email']}", styles["BodySmall"]),
        Paragraph("SOURCE INPUT FOR RESUME GENERATION", styles["Section"]),
        Paragraph("This fictional document combines an academic transcript summary and a candidate-prepared work-experience summary. Use it as source material; it is not a finished resume.", styles["BodySmall"]),
        Paragraph("EDUCATION RECORD - SYNTHETIC", styles["Section"]),
        Paragraph(f"{candidate['degree']} | {candidate['institution']} | {candidate['years']}<br/>Cumulative grade point average: {candidate['cgpa']}", styles["BodySmall"]),
    ]
    rows = [["Course", "Credits", "Grade"]] + [list(row) for row in candidate["courses"]]
    table = Table(rows, colWidths=[104*mm, 28*mm, 25*mm], repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#193B4C")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("LEADING", (0, 0), (-1, -1), 11),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F2F7F7")]),
        ("GRID", (0, 0), (-1, -1), .35, colors.HexColor("#CCD8DE")),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.extend([table, Paragraph("PROFESSIONAL EXPERIENCE - CANDIDATE SUMMARY", styles["Section"]), Paragraph(f"{candidate['role']} | {candidate['company']} | {candidate['dates']}", styles["BodySmall"])])
    for item in candidate["work"]:
        story.append(Paragraph("- " + item, styles["BodySmall"]))
    story.extend([
        Paragraph("SKILLS REPORTED BY CANDIDATE", styles["Section"]),
        Paragraph(candidate["skills"], styles["BodySmall"]),
        Paragraph("ACADEMIC PROJECT", styles["Section"]),
        Paragraph(candidate["project"], styles["BodySmall"]),
        Spacer(1, 7),
        Paragraph("All candidate names, institutions, organizations, contact details, grades, and work history in this source are fictional and created only for a software demonstration.", styles["Fine"]),
    ])
    output = OUT / candidate["file"]
    SimpleDocTemplate(str(output), pagesize=A4, rightMargin=18*mm, leftMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm, title=f"Synthetic source documents - {candidate['name']}", author="ProfileFlow Demo").build(story)
    return output


if __name__ == "__main__":
    for item in CANDIDATES:
        print(build(item))
