from flask import Flask

import sentry_sdk

def init_sentry(app: Flask, send_default_pii: bool =True):
    sentry_sdk.init(
        dsn=app.config.get('SENTRY_DSN'),
        # Add data like request headers and IP for users,
        # see https://docs.sentry.io/platforms/python/data-management/data-collected/ for more info
        send_default_pii=send_default_pii,
    )
