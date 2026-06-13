import json


def lambda_handler(event, context):
    print("Validating data...")
    print(json.dumps(event))

    return {
        "statusCode": 200,
        "step": "validate",
        "message": "Data validation completed",
        "input": event,
    }
