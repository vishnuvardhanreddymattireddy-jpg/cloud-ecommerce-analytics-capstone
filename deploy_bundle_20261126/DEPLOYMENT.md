# Deploy to Streamlit Community Cloud

This project is prepared for Streamlit Community Cloud. The root `requirements.txt` contains only the packages needed to start the app. Spark/Java model training, MySQL, and AWS S3 dependencies are optional and are not installed by the Cloud app by default. The app can seed demo accounts from Streamlit secrets.

## Publish the app

1. Put this project folder in a GitHub repository. The `.gitignore` excludes the local virtual environment, `.env`, SQLite database, local demo passwords, and `.streamlit/secrets.toml`.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) and connect the GitHub account that owns the repository.
3. Create an app using the repository, its default branch, and `app.py` as the entrypoint. Choose Python 3.12 in Advanced settings.
4. In the app's Secrets settings, paste the contents of `.streamlit/secrets.toml.example`. Replace both placeholder passwords with unique, private passwords. Do not commit the completed secrets file or reuse the local demo passwords.
5. Deploy the app and review its logs if startup reports an error.

Streamlit reads the secret tables when it creates the initial admin and customer accounts. The customer email in the example matches a bundled sample customer.

The deployed URL is internet-accessible. The bundled records are demo data; do not add real customer information to this public demo.

## Data storage

The app defaults to SQLite and local file storage, so it does not need MySQL or AWS credentials for a demo. Streamlit Community Cloud does not guarantee that local file changes persist, so orders and account changes may be lost after a rebuild or restart. For durable shared data, configure a MySQL database before using this as a public service.

## Official setup guides

- [Deploy an app](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy)
- [Configure app secrets](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management)
- [Configure Python and external packages](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/app-dependencies)
