# Upload and Run

1. Create an empty GitHub repository.
2. Add `BOOTSTRAP.yml` as `.github/workflows/bootstrap.yml` and commit it first. GitHub does not execute workflow files inside an uncommitted ZIP.
3. Upload this ZIP to repository root and commit. Bootstrap unpacks and commits it.
4. Add repository secret `NETLIFY_AUTH_TOKEN`; optionally add `NETLIFY_SITE_ID`.
5. Run **Deploy static site** in Actions.
6. To run the interactive app: install Python 3.11+, run `pip install -r app/requirements.txt`, then `streamlit run app/app.py`.
