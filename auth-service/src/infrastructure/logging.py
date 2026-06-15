import sys

import logging
from logging import FileHandler, StreamHandler, Formatter
from flask import Flask

def register_logs(app: Flask):

    formatter = Formatter(
        # "[%(asctime)s] %(levelname)s in %(module)s: %(message)s"
        "%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]"
    )

    if app.config.get('FLASK_ENV') == 'production':
        handler = StreamHandler(sys.stdout)
    else:
        handler = FileHandler("application.log")
    

    handler.setFormatter(formatter)

    app.logger.handlers.clear()
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)

    app.logger.info("Application started")
