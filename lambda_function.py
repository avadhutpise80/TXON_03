import json
from datetime import datetime, timezone


def lambda_handler(event, context):
    response = {
        "message": "Hello from TXON Task 03!",
        "status": "success",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

    return {
        "statusCode": 200,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(response)
    }