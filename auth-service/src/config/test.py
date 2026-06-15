from src.config import Config, required_env

def build_database_uri() -> str:
    return (
        "postgresql+psycopg://"
        f"{required_env('DB_USER')}:"
        f"{required_env('DB_PASSWORD')}@"
        f"{required_env('DB_HOST')}:"
        f"{required_env('DB_PORT')}/"
        f"{required_env('TEST_DB_NAME')}"
    )


class TestingConfig(Config):
    FLASK_ENV="testing"
    SQLALCHEMY_DATABASE_URI = build_database_uri()