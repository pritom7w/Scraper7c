Netlify publishes `site/` via `netlify.toml`. Create a Netlify personal access token and add it as GitHub Actions secret `NETLIFY_AUTH_TOKEN`. Optional `NETLIFY_SITE_ID` deploys to an existing site; without it, workflow requests a new site.

The Streamlit app is a separate Python runtime. Netlify static hosting does not run Streamlit. Keep its SQLite database private.
