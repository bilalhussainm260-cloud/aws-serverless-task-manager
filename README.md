# AWS Serverless Cloud Task Manager

A full-stack serverless task management web application built and deployed using AWS services.

The application allows users to create, view, and delete tasks through a web interface. The frontend communicates with a serverless REST API, while task data is stored in Amazon DynamoDB.

## Architecture

User
↓
Amazon CloudFront
↓
Amazon S3
↓
Amazon API Gateway
↓
AWS Lambda (Python)
↓
Amazon DynamoDB

## AWS Services Used

- Amazon S3 – Hosts the static frontend files
- Amazon CloudFront – Provides secure content delivery for the frontend
- Amazon API Gateway – Provides API endpoints for the application
- AWS Lambda – Runs the backend application logic using Python
- Amazon DynamoDB – Stores task data
- AWS IAM – Provides permissions between AWS services

## Features

- Add new tasks
- View existing tasks
- Delete tasks
- Serverless backend architecture
- Persistent task storage with DynamoDB
- Frontend delivered through CloudFront
- REST API integration between frontend and backend

## Technologies

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- AWS Lambda

### Cloud
- AWS S3
- AWS CloudFront
- AWS API Gateway
- AWS DynamoDB
- AWS IAM

## Project Structure

```text
aws-serverless-task-manager/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│   └── config.js
│
├── backend/
│   └── lambda_function.py
│
├── screenshots/
│   ├── application.png
│   ├── cloudfront.png
│   ├── api-gateway-routes.png
│   ├── lambda-function.png
│   ├── dynamodb-table.png
│   └── dynamodb-items.png
│
└── README.md
