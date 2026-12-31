# Algorithm Academy CRM and online school

## Pilot delivery order

1. **Trial booking:** Guardian selects an available time and provides an email without creating an account. Staff publishes available slots, reviews reservations, and records a completed trial. The prototype implements this loop locally. Before public use, add abuse throttling, confirmations, a way to cancel/reschedule, clear time-zone display for families, and secure hosting. The marketing homepage remains separate until the public trial path is ready.
2. **Enrollment:** After a completed trial, send a single-use, expiring invitation to a verified guardian address. Admin reviews and approves the family before learner access or profile creation. Use a consistent checklist, a manual resolution path for families who cannot complete standard verification, and an audit trail. Email verification is not identity or guardianship verification. Record the applicable consent and access decisions; do not require unrelated identity documents or use automated demographic screening.
3. **Lessons and progress:** Staff assigns students to teachers. Teachers record a lesson summary, reviewed skill tags, evidence, and a next step after each lesson. Separate staff-only notes from guardian-visible summaries. Graph observable evidence by skill over time (introduced, practiced, independently demonstrated); do not equate keyword frequency with mastery. Scope teacher access to assigned learners and guardian access to their own family. Start curriculum privately with learning paths, tutorials, documentation, assignments, submissions and feedback.
4. **Student code showcase:** Private to approved school members; begin with opt-in, teacher-moderated code snippets with pseudonyms. Render snippets as text, never as executable HTML or code. Add reporting, removal, and review for personal information or pasted secrets. No direct messages, contact sharing, or public indexing at launch.
5. **Events and competitions:** Admin creates events, notifies eligible opted-in families, and opens registration with capacity and a minimum turnout. Confirm or cancel explicitly, with clear notices. Begin with teacher-supervised submissions for hackathons and competitions. Real-time code wars or arbitrary execution are a separate release with stricter isolation, abuse controls, and supervision.

## Original curriculum

Author an independent **Algorithm Foundations** series: original challenge titles, wording, stories, data sets, examples, rubrics and solutions. Teach sequence, conditions, loops, arrays, strings, debugging and search before full-stack projects, deployment and hosting. Introduce responsible AI-assisted coding throughout: explain generated code, run tests, verify results, and never paste private data. Do not republish Coding Dojo challenge materials or student-authored files without documented rights. See [U.S. Copyright Office Circular 33](https://www.copyright.gov/circs/circ33.pdf) for the distinction between methods and their particular expression; this is not a clearance of a third-party course or name.

## Storage and launch gate

Django uses SQLite initially. Deploy one service instance with a durable local volume (not an ephemeral serverless filesystem); use explicit migrations and verified backups/restores. Before real data, require approved retention, parental consent/safeguarding review, staff access controls, applicable access/deletion procedures, HTTPS, and a protected synthetic-data preview. Do not put learner data in Git, preview fixtures, logs or analytics. Decisions on trial schedule, program format, staffing and pricing belong with Oyama and Business Operator. No learner records, student accounts, notifications or integrations are created by this prototype.

## Run the local prototype (synthetic data only)

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-crm.txt
export SCHOOL_LOCAL_DEMO=1 DJANGO_SETTINGS_MODULE=school_crm.settings
python -m django migrate
python -m django createsuperuser
python -m django runserver 127.0.0.1:8000
```

Sign in to `http://127.0.0.1:8000/admin/`, create a future published trial slot (time zone UTC), then book it at `http://127.0.0.1:8000/trial/` with a synthetic email. Use the admin booking list to review it. Completion is blocked before the slot starts. The local server is not a deployable operator surface. For local verification, use `python -m django test school_crm` and `python -m unittest discover -s tests -v`.
