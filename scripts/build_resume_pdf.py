from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, KeepTogether
from reportlab.lib.colors import HexColor
from xml.sax.saxutils import escape
import os

OUT = os.environ.get("RESUME_OUTPUT", "public/Aryan-resume.pdf")

TEAL = HexColor("#144941")
DARK = HexColor("#283136")
MUTED = HexColor("#566468")
RULE = HexColor("#B9CEC8")
LINK = HexColor("#245B80")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Name", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=19, leading=21, alignment=TA_CENTER, textColor=TEAL, spaceAfter=1.5))
styles.add(ParagraphStyle(name="Role", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=8.1, leading=9.4, alignment=TA_CENTER, textColor=HexColor("#344644"), spaceAfter=1.4))
styles.add(ParagraphStyle(name="Contact", parent=styles["Normal"], fontName="Helvetica", fontSize=7.1, leading=8.6, alignment=TA_CENTER, textColor=DARK, spaceAfter=1))
styles.add(ParagraphStyle(name="BodyCustom", parent=styles["Normal"], fontName="Helvetica", fontSize=8.05, leading=9.45, textColor=DARK, spaceAfter=1.3))
styles.add(ParagraphStyle(name="Skill", parent=styles["Normal"], fontName="Helvetica", fontSize=7.9, leading=9.0, textColor=DARK, spaceAfter=0.6))
styles.add(ParagraphStyle(name="Section", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=9.1, leading=10, textColor=TEAL, spaceBefore=4.2, spaceAfter=1.8))
styles.add(ParagraphStyle(name="Project", parent=styles["Normal"], fontName="Helvetica", fontSize=8.05, leading=9.1, textColor=DARK, spaceBefore=1.1, spaceAfter=0.6))
styles.add(ParagraphStyle(name="BulletCustom", parent=styles["Normal"], fontName="Helvetica", fontSize=7.65, leading=8.85, leftIndent=9, firstLineIndent=-7, textColor=DARK, spaceAfter=0.35))
styles.add(ParagraphStyle(name="Small", parent=styles["Normal"], fontName="Helvetica", fontSize=7.6, leading=8.7, textColor=DARK, spaceAfter=0.6))


def section(title, story):
    story.append(Paragraph(escape(title.upper()), styles["Section"]))
    story.append(HRFlowable(width="100%", thickness=0.45, color=RULE, spaceBefore=0, spaceAfter=2))


def link(url, label=None):
    label = label or url
    return f'<link href="{escape(url)}" color="{LINK.hexval()}">{escape(label)}</link>'


def project(title, meta, items, story):
    heading = f'<b><font color="{TEAL.hexval()}">{escape(title)}</font></b> <font color="{MUTED.hexval()}"> | {escape(meta)}</font>'
    block = [Paragraph(heading, styles["Project"])]
    for item in items:
        block.append(Paragraph("- " + item, styles["BulletCustom"]))
    story.append(KeepTogether(block))


story = []
story.append(Paragraph("ARYAN MISHRA", styles["Name"]))
story.append(Paragraph("ENTRY-LEVEL DATA ANALYST  |  BUSINESS INTELLIGENCE  |  ANALYTICS &amp; REPORTING", styles["Role"]))
story.append(Paragraph("India  |  Open to Remote  |  +91 9648261916  |  aryan34575@gmail.com", styles["Contact"]))
story.append(Paragraph(
    f"LinkedIn: {link('https://www.linkedin.com/in/aryan-mishra-817101413')}  |  "
    f"GitHub: {link('https://github.com/aryan34575-droid')}  |  "
    f"Portfolio: {link('https://aryan-portfolio-two-ruby.vercel.app')}", styles["Contact"]))
story.append(Spacer(1, 2))

section("Professional Summary", story)
story.append(Paragraph(
    "B.Sc. Mathematics graduate (2024) with project-based experience in business and financial data analysis, data-quality checks, exploratory analysis, KPI reporting and Python-based analytics tools. Built an Amazon India sales analysis using a 128K-row dataset and a Streamlit Excel/CSV analytics workspace with automated core tests. Applies Excel, SQL, Python/Pandas and Power BI-related reporting skills to structure data, examine trends and communicate evidence-backed findings. Also contributes to project-based AI output evaluation, focusing on accuracy and guideline adherence.",
    styles["BodyCustom"]))

section("Technical Skills", story)
for label, content in [
    ("Data & Querying", "SQL, joins, filtering, aggregations, data reconciliation"),
    ("Programming & Analysis", "Python, Pandas, NumPy, exploratory data analysis, data cleaning and validation"),
    ("BI & Spreadsheets", "Microsoft Excel, Power BI, KPI reporting, dashboarding, charts and business reporting"),
    ("Analytical Methods", "Descriptive statistics, trend and comparative analysis, anomaly review, metric definition and documentation"),
]:
    story.append(Paragraph(f"<b>{escape(label)}:</b> {escape(content)}", styles["Skill"]))

section("Selected Analytics Projects", story)
project("Amazon India Sales Analytics", "Python / Pandas / SQL / DuckDB workflow / Dashboard", [
    "Analyzed a supplied marketplace export with 128,976 source rows; removed 959 exact duplicate rows and produced a 128,017-row cleaned dataset with explicit mixed-format date parsing.",
    "Documented 120,229 distinct orders, INR 78.18M recorded Amount, INR 650.26 average recorded order value and a 14.28% cancelled-order share; kept missing Amount values un-imputed.",
    "Built category, monthly, state, order-status and B2B/B2C analysis with a public-safe aggregate dashboard, validation notes and follow-up business questions. Amount is recorded sales, not profit.",
    f"GitHub: {link('https://github.com/aryan34575-droid/amazon-india-sales-analytics')}"
], story)
project("Aryan Data Analyst Pro", "Python / Pandas / Streamlit / Plotly", [
    "Built a Streamlit Excel/CSV analytics workspace with multi-sheet upload, data profiling, conservative cleaning, KPI summaries, trend and segment analysis, anomaly review, interactive charts and exportable reports.",
    "Separated reusable analytics functions from the interface; eight core unit tests using synthetic fixtures pass in GitHub Actions. This is unit-test evidence, not full end-to-end or production validation.",
    "Added DAX and Power Query helper exports for Power BI workflows; the application does not generate a .pbix file.",
    f"GitHub: {link('https://github.com/aryan34575-droid/Aryan-Data-Analyst')}"
], story)
project("Tata Motors FY2023-FY2025 Business & Financial Analysis", "Excel / Financial KPI Analysis", [
    "Prepared an independent three-year case study using public company disclosures, comparing consolidated financial performance and Passenger Vehicle, Commercial Vehicle and JLR segment indicators.",
    "Organized KPI movement, year-over-year analysis, charts and a source register in a supporting workbook. Independent work; not affiliated with or endorsed by Tata Motors.",
    f"GitHub: {link('https://github.com/aryan34575-droid/tata-motors-fy23-fy25-data-analysis')}"
], story)

section("Project-Based Experience", story)
project("Outlier AI - AI Model Evaluation Contributor", "Remote, project-based | 2024-Present", [
    "Review AI-generated responses against task-specific guidelines for accuracy, relevance, reasoning consistency and instruction adherence.",
    "Identify inconsistencies and quality issues and provide structured feedback while following project requirements."
], story)
project("AfterQuery - Research & Evaluation Contributor", "Project-based", [
    "Support research and evaluation assignments by checking information quality, applying task guidelines and documenting findings."
], story)

section("Education & Certifications", story)
story.append(Paragraph("<b>B.Sc. Mathematics</b> | Dr. Ram Manohar Lohia Avadh University | 2024 | 76.71%", styles["Small"]))
story.append(Paragraph(
    "<b>Certifications:</b> Ultimate Job-Ready AI-Powered Data Analytics Course - CodeWithHarry (4 Sep 2026); Tata iQ GenAI-Powered Data Analytics Job Simulation - Forage (2 Nov 2026); Be10x AI Tools &amp; Claude Workshop (29 Mar 2026); CCC Certificate.",
    styles["Small"]))
story.append(Paragraph("<b>Languages:</b> Hindi and English", styles["Small"]))


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 7)
    canvas.setFillColor(HexColor("#737D7D"))
    canvas.drawCentredString(A4[0] / 2, 12 * mm, "ARYAN MISHRA  |  DATA ANALYST")
    canvas.restoreState()


os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
doc = SimpleDocTemplate(
    OUT, pagesize=A4, rightMargin=14 * mm, leftMargin=14 * mm,
    topMargin=10 * mm, bottomMargin=15 * mm,
    title="Aryan Mishra - Data Analyst Resume",
    author="Aryan Mishra", subject="Entry-level Data Analyst resume"
)
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUT)
