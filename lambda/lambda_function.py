
import json
import os
import uuid
import boto3
import logging

logger = logging.getLogger()
logger.setLevel(logging.INFO)

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ["TABLE_NAME"])


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(body)
    }


def lambda_handler(event, context):
    try:
        method = event["requestContext"]["http"]["method"]
        path_params = event.get("pathParameters") or {}
        task_id = path_params.get("id")

        logger.info("Processing request: %s", method)

        # Create a new task
        if method == "POST":
            body = json.loads(event.get("body") or "{}")

            if not isinstance(body, dict) or not isinstance(
                body.get("title"), str
            ) or not body["title"].strip():
                return response(400, {
                    "message": "Title is required"
                })

            description = body.get("description", "")
            if not isinstance(description, str):
                return response(400, {
                    "message": "Description must be a string"
                })

            task = {
                "taskId": str(uuid.uuid4()),
                "title": body["title"].strip(),
                "description": description,
                "status": "Pending"
            }

            table.put_item(Item=task)

            return response(201, task)

        # Retrieve a specific task
        elif method == "GET" and task_id:
            result = table.get_item(
                Key={"taskId": task_id}
            )

            if "Item" not in result:
                return response(404, {
                    "message": "Task not found"
                })

            return response(200, result["Item"])

        # List all tasks
        elif method == "GET":
            result = table.scan()
            tasks = result.get("Items", [])

            while "LastEvaluatedKey" in result:
                result = table.scan(
                    ExclusiveStartKey=result["LastEvaluatedKey"]
                )
                tasks.extend(result.get("Items", []))

            return response(200, tasks)

        # Delete a task
        elif method == "DELETE" and task_id:
            result = table.delete_item(
                Key={"taskId": task_id},
                ReturnValues="ALL_OLD"
            )

            if "Attributes" not in result:
                return response(404, {
                    "message": "Task not found"
                })

            return response(200, {
                "message": "Task deleted successfully"
            })

        return response(405, {
            "message": "Method not allowed"
        })

    except json.JSONDecodeError:
        return response(400, {
            "message": "Invalid JSON"
        })

    except Exception:
        logger.exception("Application error")

        return response(500, {
            "message": "Internal server error"
        })
