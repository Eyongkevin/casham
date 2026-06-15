from http import HTTPStatus

class APIError(Exception):
    status_code = HTTPStatus.BAD_REQUEST
    code="APP_ERROR"
    message="Application error"
    should_report = False
