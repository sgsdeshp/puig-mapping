"""Config"""

import os
from dotenv import load_dotenv
from google.cloud import secretmanager

# Load environment variables from .env file (for local dev)
load_dotenv()


def get_secret(key: str, default: str = "") -> str:
    """
    Retrieves a secret.
    Priority:
    1. Environment Variable (Local .env or Cloud Run Env Var)
    2. Google Secret Manager (if 'GCP_PROJECT_ID' is set)
    3. Default value
    """
    # 1. Check for standard environment variable first
    env_val = os.getenv(key)
    if env_val:
        return env_val

    # 2. If not found, try fetching from Secret Manager
    project_id = os.getenv("GCP_PROJECT_ID")

    if project_id:
        try:
            client = secretmanager.SecretManagerServiceClient()
            # Construct the resource name of the secret version
            # Format: projects/{project}/secrets/{secret}/versions/latest
            name = f"projects/{project_id}/secrets/{key}/versions/latest"

            # Access the secret version
            response = client.access_secret_version(request={"name": name})

            # Return the decoded payload
            return response.payload.data.decode("UTF-8")
        except Exception as e:
            # helpful print for debugging deployment logs
            print(f"⚠️ Warning: Could not fetch '{key}' from Secret Manager: {e}")
            return default

    return default


class Config:
    """Config class"""

    API_URL: str = "https://api.puighitechparts.es/en"
    API_USERNAME: str | None = get_secret("PUIG_API_USERNAME")
    API_PASSWORD: str | None = get_secret("PUIG_API_PASSWORD")

    PM_DB_HOST: str | None = get_secret("PM_DB_HOST")
    PM_DB_NAME: str = "puig"
    PM_DB_USER: str | None = get_secret("PM_DB_USER")
    PM_DB_PASS: str | None = get_secret("PM_DB_PASS")
    PM_DB_PORT: str | None = get_secret("PM_DB_PORT")

    FTP_SERVER: str | None = get_secret("FTP_SERVER")
    FTP_USERNAME: str | None = get_secret("FTP_USERNAME")
    FTP_PASSWORD: str | None = get_secret("FTP_PASSWORD")
    FTP_ROOT_DIR: str | None = get_secret("FTP_ROOT_DIR")

    WASABI_ENDPOINT: str | None = get_secret("WASABI_ENDPOINT")
    WASABI_ACCESS_KEY: str | None = get_secret("WASABI_ACCESS_KEY")
    WASABI_SECRET_KEY: str | None = get_secret("WASABI_SECRET_KEY")
    WASABI_BUCKET_NAME: str | None = get_secret("WASABI_BUCKET_NAME")

    QUERIES_DIR = "sql"

    SUPPORT_EMAIL: str = "support@puremoto.co.uk"

    PROJECT_LOGGER: str | None = os.getenv("PROJECT_LOGGER")
