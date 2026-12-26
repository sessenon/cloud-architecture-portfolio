import json


def lambda_handler(event, context):
    detail = event.get("detail", {})
    instance_id = detail.get("instance-id", "unknown")
    state = detail.get("state", "unknown")
    message = f"EC2 Instance {instance_id} has been {state}."
    print(message)  # goes to CloudWatch Logs
    return {"statusCode": 200, "body": json.dumps(message)}
