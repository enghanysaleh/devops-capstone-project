# DevOps Capstone Project

[![CI Build](https://github.com/enghanysaleh/devops-capstone-project/actions/workflows/ci-build.yaml/badge.svg)](https://github.com/enghanysaleh/devops-capstone-project/actions/workflows/ci-build.yaml)









## Customer Accounts Microservice

A RESTful Customer Accounts microservice developed using Python, Flask, and SQLAlchemy.

## Features

- Create customer accounts
- List customer accounts
- Read customer account details
- Update customer accounts
- Delete customer accounts
- CORS support
- Security headers using Flask-Talisman
- Automated tests using Nose
- Continuous Integration using GitHub Actions

## Run Locally

Install dependencies:

    pip install -r requirements.txt

Start the application:

    python app.py

The application runs on port 8000.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | /accounts | Create account |
| GET | /accounts | List accounts |
| GET | /accounts/{id} | Read account |
| PUT | /accounts/{id} | Update account |
| DELETE | /accounts/{id} | Delete account |

## Testing

Run:

    PYTHONPATH="$PWD" python -m nose -v tests

## CI/CD

GitHub Actions workflow:

    .github/workflows/ci-build.yaml

## Author

Hany Ahmed
