import os
from dotenv import load_dotenv

load_dotenv()


def get_env_variable(key: str, default=None):
    value = os.getenv(key, default)
    if value is None:
        raise ValueError(f"Missing environment variable: {key}")
    return value


class Config:
    SMTP_HOST = get_env_variable("SMTP_HOST")
    SMTP_PORT = int(get_env_variable("SMTP_PORT", 587))
    SMTP_USER = get_env_variable("SMTP_USER")
    SMTP_PASSWORD = get_env_variable("SMTP_PASSWORD")
    FROM_EMAIL = get_env_variable("FROM_EMAIL")
    PHOTOS_MENTORES_DIR = get_env_variable("PHOTOS_MENTORES_DIR")
    PHOTOS_MENTORADOS_DIR = get_env_variable("PHOTOS_MENTORADOS_DIR")
    PHOTOS_COMMON_DIR = get_env_variable("PHOTOS_COMMON_DIR")
