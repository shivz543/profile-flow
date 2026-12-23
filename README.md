# ProfileFlow local demo

ProfileFlow is a local full-stack resume workflow demo: a browser UI, a Python/FastAPI backend, and a PostgreSQL database. The API publishes interactive Swagger documentation at `/docs` and its OpenAPI schema at `/openapi.json`.

## Why PostgreSQL

SQL is a query language; PostgreSQL is a database server that speaks SQL. SQLite is also a real SQL database, but it runs as an embedded file. This demo uses PostgreSQL because it is a proper multi-user database service and gives the prototype a path toward concurrent use and server-enforced client access. The frontend never connects to PostgreSQL directly; it calls the API.

## Local setup

1. Install Python 3.10+. Since PostgreSQL is already installed, use that server; Docker is optional. Copy `.env.example` to `.env` in this project folder and set `DATABASE_URL` to your PostgreSQL username, password, host, port, and database name. For example:

   ```text
   DATABASE_URL=postgresql+psycopg://profileflow:your_password@127.0.0.1:5432/profileflow
   ```

   Create the database and login role first if they do not already exist. In pgAdmin's Query Tool connected as a PostgreSQL admin, you can run:

   ```sql
   CREATE ROLE profileflow LOGIN PASSWORD 'your_password';
   CREATE DATABASE profileflow OWNER profileflow;
   ```

   Use the same password in `DATABASE_URL`. If you already have a suitable PostgreSQL role, you can use that instead of creating `profileflow`.

2. (Optional) To run PostgreSQL in Docker instead of using your installed server, start the bundled service:

   ```powershell
   docker compose up -d db
   ```

   Docker Compose creates the `profileflow` database and keeps its data in a named volume. If you change `POSTGRES_PASSWORD`, update `DATABASE_URL` to match. Choose either the installed PostgreSQL server or the Docker service; both use the same app configuration.

3. Install the Python API dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. (Optional, for AI resume creation/revision) Create a Groq API key in [Groq Console](https://console.groq.com/keys), then add `GROQ_API_KEY=your-api-key` to your local `.env` file. The default model is `openai/gpt-oss-120b`; override it with `GROQ_MODEL` if needed.

5. Start the backend and frontend:

   ```powershell
   .\run.ps1
   ```

6. Open the app at [http://127.0.0.1:8765](http://127.0.0.1:8765) and Swagger at [http://127.0.0.1:8765/docs](http://127.0.0.1:8765/docs).

The first API startup creates the tables and seeds ten fictional Indian-candidate resumes and two client personas. The ten records cover Draft, In review, Changes requested, With client, Client changes requested, and Approved states, with activity histories through internal revision 1.3 and client Version 3. Re-running the app preserves database state. On first load, user-created resumes from the previous browser-storage prototype are imported once into PostgreSQL; its two built-in older sample profiles are replaced by the Indian-candidate seed set. For a Docker database reset, `docker compose down -v` permanently deletes its named volume. For a native PostgreSQL server, reset the demo database through pgAdmin or psql only if you intend to delete its contents.

## Demo accounts and sample data

Sign in with one of these local demo accounts. Use the role selector to switch roles; changing roles signs out and requires signing in as an account for that role. The client account determines which client's assigned resumes are visible. The Super Admin can create client logins, create Writer/Reviewer logins, assign staff to clients, change roles, and activate or deactivate accounts. Admins cannot view or reset existing users' passwords.

| Role / Client | Email | Demo password |
|---|---|---|
| Super Admin | `admin@profileflow-demo.example` | `SuperAdminDemo2026!` |
| Writer | `writer@profileflow-demo.example` | `WriterDemo2026!` |
| Reviewer | `reviewer@profileflow-demo.example` | `ReviewerDemo2026!` |
| Client · Maya Chen | `maya@aurora-demo.example` | `MayaDemo2026!` |
| Client · Dev Patel | `dev@aurora-demo.example` | `DevDemo2026!` |

Passwords are stored as salted PBKDF2 hashes and login issues a 12-hour server-side session. Client API requests are scoped to the authenticated client account; Writer/Reviewer accounts are scoped to their client assignment unless granted all-client access. Client responses show published content and omit internal reviewer comments and source text. This is prototype authentication; use unique passwords and add production identity/security controls before deployment.

## Upload these source PDFs in the demo

These two PDFs are **input documents**, not finished resumes. Each combines a clearly marked synthetic education transcript summary with a work-experience summary, candidate-reported skills, and an academic project. Upload either file through **New resume** as Writer; choose a client and click **Generate with AI**. After you add the Groq key, the AI should create a resume from the education and professional-experience facts in that PDF.

- `sample_uploads/Kavya_Srinivasan_Transcript_and_Work_Experience.pdf` - fictional B.Com. Finance transcript and accounts-executive work summary.
- `sample_uploads/Ishaan_Chatterjee_Transcript_and_Work_Experience.pdf` - fictional computer-science transcript and quality-assurance work summary.

Both use Indian names and locations, fake `example.com` email addresses, and fictional colleges and employers. The earlier Jordan/Priya sample PDFs are retained from the previous prototype iteration; use the two named Indian-candidate source PDFs above for the manager demo.

## Workflow and API

- Writer uploads PDF/DOCX and optionally uses Groq to create a first resume draft.
- Reviewer adds comments, returns the draft, or forwards an approved revision to the client.
- Writer can use the separate feedback prompt to revise against unresolved comments and source text.
- Reviewer revisions increment internal revisions (1.0, 1.1, 1.2); a client return starts a new client-facing cycle (2.0). Clients see published version numbers only.
- Client can approve or request changes through the selected demo persona.
- Resume payloads, comments, activity history, and client accounts are stored in PostgreSQL. A demo seed file is used only to initialize a fresh database.
- API routes are documented by Swagger UI. AI generation and revision routes return a setup message when `GROQ_API_KEY` is absent; the seeded workflows still work.

## Notes

- This is a local prototype with demo credentials and database defaults; do not deploy it as a production identity system. The activity history is not a tamper-resistant compliance audit system.
- Groq model availability and rate limits can change. Use synthetic sample resumes for the demo; do not send real candidate information without the required approval.
- Scanned/image-only PDFs are not OCR'd.
