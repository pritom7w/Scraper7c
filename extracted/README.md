# Data Scrapper Upload & Run (Safe Edition)

A privacy-conscious contact-data manager. Imports CSV/XLSX records you are authorized to process, validates and deduplicates, stores locally in SQLite, supports search and CSV/JSON export, and includes Netlify + GitHub Actions files.

**This edition intentionally does not crawl third-party websites or bulk-extract personal email addresses.** It replaces that functionality with user-controlled import and management.

## Run
Python 3.11+: `pip install -r app/requirements.txt`, then `streamlit run app/app.py`.

## GitHub ZIP bootstrap
GitHub cannot run a workflow present only inside a ZIP. Create a repository, commit `BOOTSTRAP.yml` as `.github/workflows/bootstrap.yml`, then upload this ZIP to the repo root and commit. The bootstrap safely expands it. Add `NETLIFY_AUTH_TOKEN` in repository Actions secrets and run Deploy static site. `NETLIFY_SITE_ID` is optional for an existing site.

Netlify hosts the static landing page only. Streamlit is a Python app and needs a Python-capable host or local runtime. Private contacts stay in local SQLite, ignored by Git.
