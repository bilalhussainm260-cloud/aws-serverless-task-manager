import json
import os
import uuid
from datetime import datetime, timezone

import boto3

# Connect to DynamoDB
dynamodb = boto3.resource("dynamodb")

# Lambda environment variable:
# TABLE_NAME = cloudtasks
table = dynamodb.Table(os.environ["TABLE_NAME"])


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "GET,POST,DELETE,OPTIONS"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):
    try:
        # Get HTTP method and path from API Gateway HTTP API
        request_context = event.get("requestContext", {})
        http_context = request_context.get("http", {})

        method = http_context.get("method", "")
        path = event.get("rawPath", "")

        # Handle CORS preflight
        if method == "OPTIONS":
            return response(200, {"message": "OK"})

        # -------------------------
        # GET /tasks
        # -------------------------
        if method == "GET" and path == "/tasks":
            result = table.scan()

            items = result.get("Items", [])

            # Sort newest tasks first
            items.sort(
                key=lambda item: item.get("createdAt", ""),
                reverse=True
            )

            return response(200, items)

        # -------------------------
        # POST /tasks
        # -------------------------
        if method == "POST" and path == "/tasks":
            body = json.loads(event.get("body") or "{}")

            title = body.get("title", "").strip()

            if not title:
                return response(
                    400,
                    {"message": "Task title is required"}
                )

            task = {
                "id": str(uuid.uuid4()),
                "title": title,
                "completed": False,
                "createdAt": datetime.now(timezone.utc).isoformat()
            }

            table.put_item(Item=task)

            return response(201, task)

        # -------------------------
        # DELETE /tasks/{id}
        # -------------------------
        if method == "DELETE" and path.startswith("/tasks/"):
            task_id = path.split("/")[-1]

            if not task_id:
                return response(
                    400,
                    {"message": "Task ID is required"}
                )

            table.delete_item(
                Key={
                    "id": task_id
                }
            )

            return response(
                200,
                {
                    "message": "Task deleted successfully",
                    "id": task_id
                }
            )

        # Route not found
        return response(
            404,
            {
                "message": "Route not found",
                "method": method,
                "path": path
            }
        )

    except Exception as error:
        print(f"ERROR: {str(error)}")

        return response(
            500,
            {
                "message": "Internal server error",
                "error": str(error)
            }
        )