"""Unit tests for the Lambda handler (src/handler.py)."""
import json
import os
import sys

# handler.py lives in ../src, so add it to the import path.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from handler import lambda_handler  # noqa: E402


def test_health():
    # Simulates API Gateway calling the Lambda on /health.
    result = lambda_handler({"path": "/health"}, None)
    assert result["statusCode"] == 200
    assert json.loads(result["body"])["status"] == "ok"


def test_home():
    result = lambda_handler({"path": "/"}, None)
    assert result["statusCode"] == 200
