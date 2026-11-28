"""AWS Lambda handler for the demo API (served through API Gateway)."""
import json


def _response(status, body):
    # API Gateway's proxy integration expects this exact response shape.
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }


def lambda_handler(event, context):
    path = event.get("path", "/")

    # Health endpoint used by the pipeline's smoke test.
    if path == "/health":
        return _response(200, {"status": "ok"})

    return _response(
        200, {"message": "Hello from the pipeline", "version": "1.0"}
    )
