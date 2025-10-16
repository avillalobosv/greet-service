from handler import lambda_handler
import json

def test_lambda_handler_default():
    r = lambda_handler({}, None)
    assert r["statusCode"] == 200
    body = json.loads(r["body"])
    assert "message" in body
    assert body["message"].startswith("Hello")

def test_lambda_handler_name():
    r = lambda_handler({"name": "Ana"}, None)
    body = json.loads(r["body"])
    assert body["message"] == "Hello, Ana!"

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from handler import lambda_handler
import json
