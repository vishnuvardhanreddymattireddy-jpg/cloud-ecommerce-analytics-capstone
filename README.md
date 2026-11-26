# Cloud E-Commerce Analytics

This repository deploys the capstone app to Streamlit Community Cloud. The full project source is in `project_source.zip`; the small root `app.py` launcher unpacks and runs it. The dependency files at the repository root are used by Streamlit Cloud.

## Deploy

Choose this repository, branch `main`, and entrypoint `app.py` in Streamlit Community Cloud. For demo logins, configure the account values in Streamlit app secrets using the example at `.streamlit/secrets.toml.example` inside the source archive.

Local passwords, SQLite data, and the virtual environment are excluded from the public source. Community Cloud's local SQLite storage can reset when the app restarts.
