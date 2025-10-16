import json
from datetime import datetime

def lambda_handler(event, context):
    name = event.get("name", "world") if isinstance(event, dict) else "world"
    body = {
        "message": f"Hello, {name}!",
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    return {
        "statusCode": 200,
        "body": json.dumps(body)
    }

if __name__ == "__main__":
    print(lambda_handler({"name": "Allison"}, None))
