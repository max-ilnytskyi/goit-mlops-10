import json
import time


def lambda_handler(event, context):
    print("Logging training metrics...")
    print(json.dumps(event))

    metrics = {"accuracy": 0.91, "loss": 0.12, "timestamp": int(time.time())}

    return {
        "statusCode": 200,
        "step": "log_metrics",
        "message": "Metrics logged successfully",
        "metrics": metrics,
        "input": event,
    }
