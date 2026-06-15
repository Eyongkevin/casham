import pytest

from flask_migrate import upgrade, downgrade

from src.app import create_app
from src.config.map import config_map
from src.core.extensions import db


@pytest.fixture(scope="session")
def app():
    app = create_app(config_map['testing'])

    with app.app_context():
        upgrade()
    yield app
    with app.app_context():
        downgrade(revision='base')

@pytest.fixture
def session(app):

    connection = db.engine.connect()
    transaction = connection.begin()

    session = db.create_scoped_session(
        options={"bind": connection}
    )

    db.session = session

    yield session

    transaction.rollback()
    connection.close()