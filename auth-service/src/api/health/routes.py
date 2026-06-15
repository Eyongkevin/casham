from flask import current_app
from flask_restx import Namespace, Resource

health_ns = Namespace(
    "health",
    description="Health Check"
)

@health_ns.route("/")
class HealthResource(Resource):
    def get(self):
        current_app.logger.info('Healthy check successfully!!')
        return {
            "status": "healthy"
        }, 200