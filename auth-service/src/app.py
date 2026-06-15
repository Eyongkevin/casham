from flask import Flask

from src.core.extensions import db, migrate, api
from src.config import Config
from src.infrastructure.logging import register_logs
from src.core.handlers import register_exception_handlers

from src.models import register_models

from src.infrastructure.sentry import init_sentry

from src.api.health.routes import health_ns

def create_app(config_obj: type[Config]) -> Flask:
    app = Flask(__name__)
    
    app.config.from_object(config_obj)

    register_extension(app)

    register_namespace()

    register_logs(app)

    register_exception_handlers(app)

    init_sentry(app)

    register_models()

    return app


def register_extension(app: Flask):
    db.init_app(app)
    migrate.init_app(app, db)
    api.init_app(app)

def register_namespace():
    api.add_namespace(
        health_ns,
        path="/health"
    )