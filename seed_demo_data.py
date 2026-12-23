"""Generate ten fully fictional Indian-candidate resume workflow examples."""
import json
from pathlib import Path

OUT = Path(__file__).parent / "demo_seed.json"

PEOPLE = [
    {
        "id": "r-301", "name": "Aditi Kulkarni", "target": "Business Analyst", "email": "aditi.kulkarni.demo@example.com", "location": "Pune, Maharashtra", "linkedin": "linkedin.com/in/aditi-kulkarni-demo",
        "summary": "Commerce graduate with experience preparing operational reports, reconciling data, and coordinating process updates across business teams.", "education": "B.Com. in Accounting and Finance, Sahyadri Commerce College (fictional), 2022", "skills": ["Excel", "SQL basics", "Data reconciliation", "Power BI", "Process mapping"],
        "experience": [{"title": "Operations Analyst", "company": "Blue Banyan Services (fictional)", "dates": "2023 - Present", "description": "Prepare weekly service reports, check source data for inconsistencies, and coordinate issue follow-up with operations leads."}],
        "clientId": "client-maya", "clientName": "Maya Chen", "version": 1, "rev": 0, "status": "In review", "visible": 0,
        "comments": [{"by": "Reviewer", "text": "Please clarify which teams use the weekly report and keep the impact statement tied to the source details.", "time": "Oct 5, 2026 · 10:15 AM", "resolved": False}],
        "history": [["Resume created", "Writer uploaded the candidate education and experience source documents · Internal v1.0", "Oct 5, 2026 · 9:20 AM"], ["AI draft generated", "Initial full resume generated from synthetic source information · Internal v1.0", "Oct 5, 2026 · 9:24 AM"], ["Submitted for review", "Writer sent internal v1.0 to Reviewer · Client Version 1", "Oct 5, 2026 · 9:40 AM"], ["Review comment added", "Reviewer requested clarification of report users and source-backed impact · v1.0", "Oct 5, 2026 · 10:15 AM"]],
    },
    {
        "id": "r-302", "name": "Nikhil Verma", "target": "Software Engineer", "email": "nikhil.verma.demo@example.com", "location": "Bengaluru, Karnataka", "linkedin": "linkedin.com/in/nikhil-verma-demo",
        "summary": "Software engineer with experience developing and supporting backend services, writing automated tests, and collaborating with product teams on scheduled releases.", "education": "B.Tech. in Computer Science, Riverstone Institute of Technology (fictional), 2021", "skills": ["Java", "Spring Boot", "REST APIs", "PostgreSQL", "JUnit", "Git"],
        "experience": [{"title": "Software Engineer", "company": "Cedarline Digital (fictional)", "dates": "2021 - Present", "description": "Build Java API features, add unit tests, troubleshoot service issues, and coordinate code reviews with a six-person engineering team."}],
        "clientId": "client-dev", "clientName": "Dev Patel", "version": 1, "rev": 0, "status": "With client", "visible": 1,
        "comments": [{"by": "Reviewer", "text": "Please make the API ownership clearer in the final draft.", "time": "Oct 2, 2026 · 11:15 AM", "resolved": True}],
        "history": [["Resume created", "Candidate source documents uploaded and captured · Internal v1.0", "Oct 2, 2026 · 9:00 AM"], ["AI draft generated", "Initial resume generated · Internal v1.0", "Oct 2, 2026 · 9:05 AM"], ["Review comment added", "Reviewer requested clearer description of API work · v1.0", "Oct 2, 2026 · 10:20 AM"], ["AI feedback revision generated", "Writer applied reviewer feedback · Internal v1.1", "Oct 2, 2026 · 10:45 AM"], ["Revision submitted", "Writer submitted internal v1.1 for review · Client Version 1", "Oct 2, 2026 · 11:00 AM"], ["Sent to client", "Reviewer approved and shared Client Version 1", "Oct 2, 2026 · 11:15 AM"]],
    },
    {
        "id": "r-303", "name": "Meera Iyer", "target": "Human Resources Coordinator", "email": "meera.iyer.demo@example.com", "location": "Chennai, Tamil Nadu", "linkedin": "linkedin.com/in/meera-iyer-demo",
        "summary": "Human resources professional experienced in interview scheduling, employee record coordination, and onboarding support for growing teams.", "education": "MBA in Human Resources, Marina School of Management (fictional), 2020", "skills": ["Recruitment coordination", "Onboarding", "HRIS", "Interview scheduling", "Excel"],
        "experience": [{"title": "HR Executive", "company": "Mango Tree Logistics (fictional)", "dates": "2020 - Present", "description": "Coordinate interview calendars, maintain employee files, prepare onboarding checklists, and respond to routine employee queries."}],
        "clientId": "client-maya", "clientName": "Maya Chen", "version": 1, "rev": 1, "status": "Approved", "visible": 1,
        "comments": [{"by": "Reviewer", "text": "Add the onboarding coordination responsibility to the opening summary.", "time": "Oct 1, 2026 · 10:00 AM", "resolved": True}],
        "history": [["Resume created", "Candidate profile and education details captured · Internal v1.0", "Sep 30, 2026 · 9:00 AM"], ["AI draft generated", "Initial full resume generated · Internal v1.0", "Sep 30, 2026 · 9:05 AM"], ["Submitted for review", "Writer submitted internal v1.0", "Sep 30, 2026 · 9:30 AM"], ["Review comment added", "Reviewer asked to surface onboarding work · v1.0", "Oct 1, 2026 · 10:00 AM"], ["AI feedback revision generated", "Opening summary revised from reviewer feedback · Internal v1.1", "Oct 1, 2026 · 10:20 AM"], ["Sent to client", "Reviewer approved Client Version 1", "Oct 1, 2026 · 10:45 AM"], ["Client approved", "Client approved Client Version 1", "Oct 1, 2026 · 2:10 PM"]],
    },
    {
        "id": "r-304", "name": "Arjun Reddy", "target": "Data Analyst", "email": "arjun.reddy.demo@example.com", "location": "Hyderabad, Telangana", "linkedin": "linkedin.com/in/arjun-reddy-demo",
        "summary": "Data analyst with experience preparing SQL-based reports and dashboards for sales and supply-chain teams. Expanded the original summary after client feedback; this new cycle is awaiting Writer updates.", "education": "B.Sc. in Statistics, Deccan Valley University (fictional), 2021", "skills": ["SQL", "Power BI", "Excel", "Data cleaning", "Dashboard design"],
        "experience": [{"title": "Reporting Analyst", "company": "Marigold Retail Systems (fictional)", "dates": "2021 - Present", "description": "Maintain SQL reports and Power BI dashboards for sales and inventory review; investigate data-quality issues with business users."}],
        "clientId": "client-dev", "clientName": "Dev Patel", "version": 2, "rev": 0, "status": "Client changes requested", "visible": 1,
        "comments": [{"by": "Client", "text": "Please shorten the summary and bring the inventory dashboard experience forward.", "time": "Oct 4, 2026 · 3:10 PM", "resolved": False}],
        "history": [["Resume created", "Education and experience details uploaded · Internal v1.0", "Oct 1, 2026 · 9:00 AM"], ["AI draft generated", "Initial resume generated · Internal v1.0", "Oct 1, 2026 · 9:05 AM"], ["Submitted for review", "Writer submitted internal v1.0", "Oct 1, 2026 · 9:35 AM"], ["Sent to client", "Reviewer approved Client Version 1", "Oct 1, 2026 · 10:00 AM"], ["Client requested changes", "Client returned Version 1; new client-facing cycle started at Internal v2.0", "Oct 4, 2026 · 3:10 PM"]],
        "published": {"summary": "Data analyst experienced in SQL reporting and dashboard preparation for business teams.", "experience": [{"title": "Reporting Analyst", "company": "Marigold Retail Systems (fictional)", "dates": "2021 - Present", "description": "Maintain SQL reports and Power BI dashboards for sales and inventory review; investigate data-quality issues with business users."}]},
    },
    {
        "id": "r-305", "name": "Sana Khan", "target": "Financial Analyst", "email": "sana.khan.demo@example.com", "location": "Mumbai, Maharashtra", "linkedin": "linkedin.com/in/sana-khan-demo",
        "summary": "Finance professional with experience compiling monthly variance reports, checking ledger entries, and preparing analysis for budget discussions.", "education": "M.Com. in Finance, Western Harbour University (fictional), 2022", "skills": ["Financial analysis", "Excel", "Variance reporting", "Ledger reconciliation", "PowerPoint"],
        "experience": [{"title": "Finance Associate", "company": "Juniper Coast Foods (fictional)", "dates": "2022 - Present", "description": "Compile monthly expense reports, reconcile selected ledger accounts, and prepare budget variance notes for finance managers."}],
        "clientId": "client-maya", "clientName": "Maya Chen", "version": 1, "rev": 1, "status": "Changes requested", "visible": 0,
        "comments": [{"by": "Reviewer", "text": "Please separate recurring reporting from reconciliation work and avoid implying budget ownership.", "time": "Oct 5, 2026 · 9:45 AM", "resolved": False}],
        "history": [["Resume created", "Candidate source details received · Internal v1.0", "Oct 4, 2026 · 1:00 PM"], ["AI draft generated", "Initial resume generated · Internal v1.0", "Oct 4, 2026 · 1:05 PM"], ["Submitted for review", "Writer submitted internal v1.0", "Oct 4, 2026 · 1:20 PM"], ["Review comment added", "Reviewer requested clearer distinction of duties and scope · v1.0", "Oct 5, 2026 · 9:45 AM"], ["Returned to Writer", "Reviewer requested changes · Internal v1.0", "Oct 5, 2026 · 9:50 AM"]],
    },
    {
        "id": "r-306", "name": "Karthik Menon", "target": "Visual Designer", "email": "karthik.menon.demo@example.com", "location": "Kochi, Kerala", "linkedin": "linkedin.com/in/karthik-menon-demo",
        "summary": "Early-career visual designer with academic project experience creating digital layouts, brand assets, and presentation materials.", "education": "B.Des. in Communication Design, Coastline Design Institute (fictional), 2025", "skills": ["Figma", "Illustrator", "Typography", "Layout design", "Prototyping"],
        "experience": [{"title": "Design Intern", "company": "Paper Kite Studio (fictional)", "dates": "Jan 2025 - Jun 2025", "description": "Prepared social media layout variations, updated design files, and incorporated feedback from a senior designer."}],
        "clientId": "client-dev", "clientName": "Dev Patel", "version": 1, "rev": 0, "status": "Draft", "visible": 0,
        "comments": [],
        "history": [["Resume created", "Writer uploaded a fictional education transcript and experience summary · Internal v1.0", "Oct 5, 2026 · 11:10 AM"], ["AI draft generated", "Initial resume draft generated and saved for Writer review · Internal v1.0", "Oct 5, 2026 · 11:15 AM"]],
    },
    {
        "id": "r-307", "name": "Priya Desai", "target": "Project Coordinator", "email": "priya.desai.demo@example.com", "location": "Ahmedabad, Gujarat", "linkedin": "linkedin.com/in/priya-desai-demo",
        "summary": "Project coordinator with experience tracking delivery schedules, recording decisions, and coordinating stakeholders across technology implementation projects.", "education": "BBA in Operations Management, Sabarmati Business College (fictional), 2019", "skills": ["Project tracking", "Meeting facilitation", "Risk logs", "Excel", "Jira"],
        "experience": [{"title": "Project Coordinator", "company": "Copperleaf Systems (fictional)", "dates": "2019 - Present", "description": "Track milestones and risks for internal software rollouts, prepare weekly status summaries, and coordinate decisions across business and technology teams."}],
        "clientId": "client-maya", "clientName": "Maya Chen", "version": 3, "rev": 0, "status": "Approved", "visible": 3,
        "comments": [{"by": "Reviewer", "text": "Clarify the number of parallel workstreams supported.", "time": "Sep 28, 2026 · 9:30 AM", "resolved": True}, {"by": "Client", "text": "Please make the summary more concise and highlight stakeholder coordination.", "time": "Oct 1, 2026 · 3:00 PM", "resolved": True}],
        "history": [["Resume created", "Source details captured · Internal v1.0", "Sep 25, 2026 · 9:00 AM"], ["AI draft generated", "Initial resume generated · Internal v1.0", "Sep 25, 2026 · 9:05 AM"], ["Review comment added", "Reviewer requested workstream scope · v1.0", "Sep 28, 2026 · 9:30 AM"], ["AI feedback revision generated", "Writer revised from reviewer comments · Internal v1.1", "Sep 28, 2026 · 10:00 AM"], ["Sent to client", "Reviewer approved Client Version 1", "Sep 28, 2026 · 10:30 AM"], ["Client requested changes", "Client opened Version 2 cycle at Internal v2.0", "Oct 1, 2026 · 3:00 PM"], ["AI feedback revision generated", "Writer incorporated client feedback · Internal v2.0", "Oct 1, 2026 · 3:20 PM"], ["Sent to client", "Reviewer approved Client Version 2", "Oct 2, 2026 · 11:00 AM"], ["Client requested changes", "Client requested a final concise summary; Version 3 cycle began · Internal v3.0", "Oct 3, 2026 · 10:00 AM"], ["AI feedback revision generated", "Writer revised summary and stakeholder emphasis · Internal v3.0", "Oct 3, 2026 · 10:30 AM"], ["Sent to client", "Reviewer approved Client Version 3", "Oct 4, 2026 · 1:20 PM"], ["Client approved", "Client approved Client Version 3", "Oct 4, 2026 · 2:00 PM"]],
    },
    {
        "id": "r-308", "name": "Vivek Rao", "target": "Product Analyst", "email": "vivek.rao.demo@example.com", "location": "Noida, Uttar Pradesh", "linkedin": "linkedin.com/in/vivek-rao-demo",
        "summary": "Product analyst with experience querying product usage data, preparing adoption dashboards, and sharing findings with product managers.", "education": "B.Tech. in Information Technology, Northern Arc University (fictional), 2020", "skills": ["SQL", "Amplitude", "Excel", "Product metrics", "Dashboard reporting"],
        "experience": [{"title": "Product Analyst", "company": "Lotus Bridge Apps (fictional)", "dates": "2020 - Present", "description": "Prepare feature-adoption reports, investigate changes in funnel metrics, and collaborate with product managers on follow-up questions."}],
        "clientId": "client-dev", "clientName": "Dev Patel", "version": 2, "rev": 1, "status": "In review", "visible": 1,
        "comments": [{"by": "Reviewer", "text": "The new funnel analysis is clearer. Please confirm the adoption period in the source before approval.", "time": "Oct 5, 2026 · 10:55 AM", "resolved": False}],
        "history": [["Resume created", "Source profile uploaded · Internal v1.0", "Oct 3, 2026 · 9:00 AM"], ["AI draft generated", "Initial resume generated · Internal v1.0", "Oct 3, 2026 · 9:05 AM"], ["Sent to client", "Reviewer approved Client Version 1", "Oct 3, 2026 · 10:00 AM"], ["Client requested changes", "Client requested more detail about funnel reporting; Version 2 cycle opened · Internal v2.0", "Oct 4, 2026 · 2:00 PM"], ["AI feedback revision generated", "Writer expanded product analysis detail · Internal v2.1", "Oct 5, 2026 · 10:20 AM"], ["Submitted for review", "Writer resubmitted internal v2.1", "Oct 5, 2026 · 10:35 AM"], ["Review comment added", "Reviewer requested confirmation of source period · v2.1", "Oct 5, 2026 · 10:55 AM"]],
        "published": {"summary": "Product analyst experienced in product usage reporting and adoption dashboards.", "experience": [{"title": "Product Analyst", "company": "Lotus Bridge Apps (fictional)", "dates": "2020 - Present", "description": "Prepare feature-adoption reports, investigate changes in funnel metrics, and collaborate with product managers on follow-up questions."}]},
    },
    {
        "id": "r-309", "name": "Diya Joshi", "target": "Customer Success Associate", "email": "diya.joshi.demo@example.com", "location": "Jaipur, Rajasthan", "linkedin": "linkedin.com/in/diya-joshi-demo",
        "summary": "Customer success associate experienced in onboarding small-business customers, documenting support themes, and coordinating issue resolution with internal teams.", "education": "B.A. in Business Communication, Pink City College (fictional), 2021", "skills": ["Customer onboarding", "CRM", "Customer communication", "Issue tracking", "Reporting"],
        "experience": [{"title": "Customer Success Associate", "company": "Cobalt Banyan Software (fictional)", "dates": "2021 - Present", "description": "Guide new customers through account setup, track open issues in a CRM, and summarize recurring questions for product and support teams."}],
        "clientId": "client-maya", "clientName": "Maya Chen", "version": 2, "rev": 0, "status": "With client", "visible": 2,
        "comments": [{"by": "Reviewer", "text": "Please retain the concrete onboarding responsibilities in the second revision.", "time": "Oct 2, 2026 · 9:20 AM", "resolved": True}],
        "history": [["Resume created", "Candidate source details uploaded · Internal v1.0", "Sep 29, 2026 · 9:00 AM"], ["AI draft generated", "Initial resume generated · Internal v1.0", "Sep 29, 2026 · 9:05 AM"], ["Sent to client", "Reviewer approved Client Version 1", "Sep 29, 2026 · 10:00 AM"], ["Client requested changes", "Client requested stronger customer onboarding focus; Version 2 cycle started", "Oct 1, 2026 · 1:00 PM"], ["Review comment added", "Reviewer asked to preserve specific onboarding responsibilities · v2.0", "Oct 2, 2026 · 9:20 AM"], ["AI feedback revision generated", "Writer revised using reviewer feedback · Internal v2.1", "Oct 2, 2026 · 9:40 AM"], ["Sent to client", "Reviewer approved and sent Client Version 2", "Oct 2, 2026 · 10:10 AM"]],
    },
    {
        "id": "r-310", "name": "Rohit Banerjee", "target": "Digital Marketing Executive", "email": "rohit.banerjee.demo@example.com", "location": "Bhubaneswar, Odisha", "linkedin": "linkedin.com/in/rohit-banerjee-demo",
        "summary": "Digital marketing professional with experience scheduling campaign content, monitoring engagement reports, and coordinating updates with creative partners.", "education": "B.Com. in Marketing, Utkal Shore College (fictional), 2021", "skills": ["Campaign coordination", "SEO basics", "Social media", "Analytics", "Content calendars"],
        "experience": [{"title": "Digital Marketing Executive", "company": "Red Kite Commerce (fictional)", "dates": "2021 - Present", "description": "Coordinate campaign calendars, publish approved content, and prepare weekly engagement summaries for the marketing manager."}],
        "clientId": "client-dev", "clientName": "Dev Patel", "version": 1, "rev": 3, "status": "Changes requested", "visible": 0,
        "comments": [{"by": "Reviewer", "text": "On this third internal revision, please distinguish campaign coordination from campaign strategy and retain only claims supported by the source.", "time": "Oct 5, 2026 · 11:00 AM", "resolved": False}],
        "history": [["Resume created", "Synthetic candidate details added · Internal v1.0", "Oct 4, 2026 · 9:00 AM"], ["AI draft generated", "Initial resume generated · Internal v1.0", "Oct 4, 2026 · 9:05 AM"], ["Review comment added", "Reviewer requested clearer scope of marketing duties · v1.0", "Oct 4, 2026 · 10:00 AM"], ["AI feedback revision generated", "Writer revised the summary · Internal v1.1", "Oct 4, 2026 · 10:20 AM"], ["Submitted for review", "Writer submitted internal v1.1", "Oct 4, 2026 · 10:40 AM"], ["Review comment added", "Reviewer asked to separate coordination from strategy · v1.1", "Oct 4, 2026 · 11:15 AM"], ["AI feedback revision generated", "Writer revised supported campaign details · Internal v1.2", "Oct 4, 2026 · 11:40 AM"], ["Submitted for review", "Writer submitted internal v1.2", "Oct 4, 2026 · 12:05 PM"], ["Review comment added", "Reviewer requested one further source-backed clarification · v1.2", "Oct 5, 2026 · 11:00 AM"], ["Returned to Writer", "Resume is awaiting updates on its third internal revision, v1.3", "Oct 5, 2026 · 11:05 AM"]],
    },
]

FIELDS = ("name", "target", "email", "location", "linkedin", "summary", "education", "experience", "skills")

def build(person: dict) -> dict:
    version = person["version"]
    rev = person["rev"]
    record = {
        "id": person["id"], **{key: person[key] for key in FIELDS},
        "sourceFile": "Synthetic demo source details", "sourceText": f"Fictional candidate information for {person['name']}. Education: {person['education']}. Experience: " + " ".join(x["description"] for x in person["experience"]),
        "clientId": person["clientId"], "clientName": person["clientName"], "clientVisibleVersion": person["visible"],
        "version": version, "rev": rev, "status": person["status"], "comments": person["comments"],
        "events": [[*event] for event in reversed(person["history"])], "updated": person["history"][-1][2].split(" · ")[0],
    }
    if person["visible"]:
        record["clientPublished"] = {key: record[key] for key in FIELDS}
    if person.get("published"):
        record["clientPublished"].update(person["published"])
    return record

if __name__ == "__main__":
    OUT.write_text(json.dumps([build(person) for person in PEOPLE], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(PEOPLE)} synthetic resume workflow records to {OUT}")
