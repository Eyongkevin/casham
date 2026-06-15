from http import HTTPStatus

from src.core.exceptions import APIError

class HealthCheckError(APIError):
    status_code = HTTPStatus.INTERNAL_SERVER_ERROR
    code="HEALTH_CHECK_ERROR"
    message="Application is not healthy"
    should_report = False