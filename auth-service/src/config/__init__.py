import os

from dotenv import load_dotenv

load_dotenv()

def required_env(name: str, default: str | None = None) -> str:
    value = os.getenv(name)

    if not value:
        if default:
            return default
        raise RuntimeError(
            f"Missing environment variable: {name}"
        )

    return value

class Config:
    SECRET_KEY = required_env("SECRET_KEY")
    JWT_SECRET_KEY = required_env("JWT_SECRET_KEY")
    SENTRY_DSN= required_env('SENTRY_DSN')
    FLASK_ENV = required_env('FLASK_ENV')

    SQLALCHEMY_TRACK_MODIFICATIONS = False



def build_database_uri() -> str:
    return (
        "postgresql+psycopg://"
        f"{required_env('DB_USER')}:"
        f"{required_env('DB_PASSWORD')}@"
        f"{required_env('DB_HOST')}:"
        f"{required_env('DB_PORT')}/"
        f"{required_env('DB_NAME')}"
    )


Config.SQLALCHEMY_DATABASE_URI = build_database_uri()
