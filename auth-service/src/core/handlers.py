from http import HTTPStatus

from flask import Flask, jsonify, current_app

import sentry_sdk

from src.core.exceptions import APIError

def register_exception_handlers(app: Flask):

    @app.errorhandler(APIError)
    def api_error_handler(error: APIError):
        current_app.logger.warning(f"{error.code} {error.message}")

        if error.should_report:
            sentry_sdk.capture_exception(error)

        return jsonify({
            "success": False,
            "message": error.message,
            "code": error.code
        }), error.status_code

    @app.errorhandler(Exception)
    def unexpected_api_error_handler(error):
        current_app.logger.exception("Unexpected application error")

        sentry_sdk.capture_exception(error)

        return jsonify({
            "success": False,
            "message": "Internal server error",
            "code": "SERVER_ERROR"
        }), HTTPStatus.INTERNAL_SERVER_ERROR