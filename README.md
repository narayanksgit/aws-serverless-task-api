# AWS Serverless Task Management API

A serverless task management API built using Amazon API Gateway, AWS Lambda, Amazon DynamoDB, IAM and Amazon CloudWatch.

## Architecture

Client → API Gateway → AWS Lambda → DynamoDB

AWS Lambda uses an IAM execution role for database access and Amazon CloudWatch for logging and monitoring.

[View Architecture Diagram](architecture/)

## AWS Services Used

| Service | Purpose |
|---|---|
| Amazon API Gateway | HTTP API and request routing |
| AWS Lambda | Python-based application logic |
| Amazon DynamoDB | NoSQL database for task storage |
| AWS IAM | Access control and execution permissions |
| Amazon CloudWatch | Application logging and monitoring |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /tasks | Create a new task |
| GET | /tasks | Retrieve all tasks |
| GET | /tasks/{id} | Retrieve a specific task |
| DELETE | /tasks/{id} | Delete a task |

## Implementation Highlights

- Serverless architecture without EC2 instances.
- Python Lambda function using the Boto3 SDK.
- DynamoDB integration for persistent task storage.
- IAM-based access control for Lambda.
- Environment variables for application configuration.
- HTTP API integration with automatic deployment.
- Exception handling and HTTP status codes.
- CloudWatch logging and invocation monitoring.

## Testing and Validation

- Successfully tested Lambda using custom JSON events.
- Validated API endpoints using cURL.
- Verified task creation and retrieval in DynamoDB.
- Confirmed successful task deletion.
- Validated HTTP 404 response for deleted tasks.
- Verified Lambda execution logs in CloudWatch.

## Screenshots

- [API Gateway Routes](screenshots/api-gateway2.png) 
- [DynamoDB Table](screenshots/dynamodbtable.PNG)
- [API Testing using cURL](screenshots/api-testing.PNG)
- [CloudWatch Logs](screenshots/cloudwatch.PNG)

## Technologies

AWS | Python | Boto3 | HTTP API | NoSQL | IAM | CloudWatch

## Project Purpose

Hands-on implementation of AWS serverless architecture to demonstrate API integration, event-driven computing, database operations, security and monitoring.

This project was implemented as a learning and portfolio lab. The API was tested without client authentication and is not intended for production use.

## Author
Narayana KS
