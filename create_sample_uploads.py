from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


OUT = Path(__file__).parent / "sample_uploads"
OUT.mkdir(exist_ok=True)

PEOPLE = [
    {
        "file": "Jordan_Ellis_Candidate_Profile.pdf",
        "name": "Jordan Ellis",
        "role": "Communications Coordinator",
        "contact": "jordan.ellis@example.com | Portland, Oregon | linkedin.com/in/jordan-ellis-demo",
        "summary": "Communications professional with experience coordinating community events, preparing newsletters, and supporting digital campaigns. Interested in clear, inclusive storytelling and organized project delivery.",
        "experience": [
            ("Communications Assistant", "Evergreen Arts Collective", "2023 - Present", "Draft event announcements and monthly newsletters; coordinate content approvals with program leads; maintain the events calendar and support campaign reporting. A newsletter refresh was followed by an 18% increase in click-through rate over two quarters."),
            ("Program Coordinator", "Northside Community Center", "2021 - 2023", "Supported public workshops and community events; prepared attendee communications; coordinated schedules with volunteers and local partners."),
        ],
        "education": "Bachelor of Arts in Communication, Cascade State University, 2021",
        "skills": "Copywriting, newsletter production, event coordination, social media, project tracking, Canva, Google Workspace, basic campaign analytics",
        "project": "Neighborhood Stories Newsletter: Organized a monthly feature highlighting local artists and community programs; coordinated interviews, drafts, and publication schedule.",
    },
    {
        "file": "Priya_Nair_Candidate_Profile.pdf",
        "name": "Priya Nair",
        "role": "Junior Data Analyst",
        "contact": "priya.nair@example.com | Pune, India | linkedin.com/in/priya-nair-demo",
        "summary": "Early-career data analyst experienced in cleaning operational datasets, building dashboards, and explaining findings to non-technical teams. Interested in using reliable analysis to improve customer and business decisions.",
        "experience": [
            ("Data Analyst Intern", "Blue Oak Retail Lab", "2024 - Present", "Clean weekly sales and inventory exports using SQL and Python; build Power BI dashboards for category managers; document data definitions and investigate reporting discrepancies."),
            ("Operations Intern", "Harborlight Services", "2023 - 2024", "Consolidated service metrics from multiple spreadsheets; prepared weekly summaries for team leads; helped standardize recurring data checks."),
        ],
        "education": "Bachelor of Science in Statistics, Western Deccan University, 2023",
        "skills": "SQL, Python, pandas, Power BI, Excel, data cleaning, descriptive statistics, dashboard design, presentation",
        "project": "Retail Stockout Review: Analyzed a synthetic six-month sample of store and product records, summarized recurring stockout patterns, and presented a dashboard concept for follow-up investigation.",
    },
]


def build(person):
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="TitleBlue", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=colors.HexColor("#193B4C"), alignment=TA_LEFT, spaceAfter=5))
    styles.add(ParagraphStyle(name="Tag", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=colors.HexColor("#147D78"), spaceAfter=12))
    styles.add(ParagraphStyle(name="SectionBlue", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=colors.HexColor("#147D78"), spaceBefore=13, spaceAfter=5, uppercase=True))
    styles.add(ParagraphStyle(name="BodySmall", parent=styles["BodyText"], fontSize=9.4, leading=14, textColor=colors.HexColor("#3F4D59"), spaceAfter=5))
    styles.add(ParagraphStyle(name="Role", parent=styles["BodyText"], fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=colors.HexColor("#202B38"), spaceBefore=4, spaceAfter=2))
    styles.add(ParagraphStyle(name="Company", parent=styles["BodyText"], fontSize=9, leading=12, textColor=colors.HexColor("#718096"), spaceAfter=4))
    story = [
        Paragraph("SYNTHETIC DEMO DATA - FICTIONAL CANDIDATE", styles["Tag"]),
        Paragraph(person["name"], styles["TitleBlue"]),
        Paragraph(person["contact"], styles["BodySmall"]),
        Paragraph("Target role: " + person["role"], styles["BodySmall"]),
        Paragraph("PROFILE", styles["SectionBlue"]),
        Paragraph(person["summary"], styles["BodySmall"]),
        Paragraph("WORK EXPERIENCE", styles["SectionBlue"]),
    ]
    for title, company, dates, detail in person["experience"]:
        story.extend([
            Paragraph(title, styles["Role"]),
            Paragraph(f"{company} | {dates}", styles["Company"]),
            Paragraph(detail, styles["BodySmall"]),
        ])
    story.extend([
        Paragraph("EDUCATION", styles["SectionBlue"]),
        Paragraph(person["education"], styles["BodySmall"]),
        Paragraph("SKILLS", styles["SectionBlue"]),
        Paragraph(person["skills"], styles["BodySmall"]),
        Paragraph("SELECTED PROJECT", styles["SectionBlue"]),
        Paragraph(person["project"], styles["BodySmall"]),
        Spacer(1, 12),
        Paragraph("This source document was created for a software demonstration. All names, organizations, contact details, and work history are fictional.", styles["BodySmall"]),
    ])
    doc = SimpleDocTemplate(str(OUT / person["file"]), pagesize=letter, rightMargin=.72*inch, leftMargin=.72*inch, topMargin=.65*inch, bottomMargin=.65*inch, title=f"Synthetic Candidate Profile - {person['name']}", author="ProfileFlow Demo")
    doc.build(story)


for person in PEOPLE:
    build(person)
    print(OUT / person["file"])
