Here's a README tailored specifically for the **Casham Authentication Service**.

# Casham Authentication Service

🔐 **Casham Authentication Service** is the identity and access management component of the Casham fintech platform.

This service is responsible for user authentication, authorization, account security, session management, and identity verification.

The service is built using Flask and follows a microservice architecture designed to support modern fintech requirements such as secure authentication, auditability, scalability, and reliability.

---

## Features

### Authentication

* User Registration
* User Login
* JWT Authentication
* Refresh Tokens
* Logout
* Session Management

### Account Verification

* Email Verification
* One-Time Passwords (OTP)
* Password Reset
* Account Activation

### Security

* Password Hashing
* JWT Access Tokens
* Refresh Token Rotation
* Rate Limiting
* Device Tracking
* Audit Logging

### Future Enhancements

* Two-Factor Authentication (2FA)
* Social Login
* Biometric Authentication
* Risk-Based Authentication
* Fraud Detection Rules

---

## Technology Stack

### Core

* Python 3.12+
* Flask 3.x
* Flask-RESTX
* SQLAlchemy
* Flask-Migrate (Alembic)

### Database

* PostgreSQL

### Testing

* Pytest
* Pytest-Cov

### DevOps

* Docker
* Docker Compose
* Gunicorn
* Nginx

### Monitoring

* Sentry

---

## Project Structure

```text
casham-auth-service/

├── docker/
│   ├── app/
│   │   ├── Dockerfile
│   │   └── start_server.sh
│   │
│   ├── db/
│   │   ├── Dockerfile
│   │   └── create.sql
│   │
│   └── nginx/
│       └── nginx.conf
│
├── migrations/
│
├── src/
│   ├── api/
│   │   └── health/
│   │       └── routes.py
│   │
│   ├── config/
│   │   ├── base.py
│   │   ├── dev.py
│   │   ├── prod.py
│   │   ├── test.py
│   │   └── map.py
│   │
│   ├── core/
│   │   ├── extensions.py
│   │   ├── exceptions.py
│   │   ├── handlers.py
│   │   └── logging.py
│   │
│   ├── modules/
│   │   └── auth/
│   │       ├── models.py
│   │       ├── services.py
│   │       ├── schemas.py
│   │       ├── routes.py
│   │       └── constants.py
│   │
│   └── app.py
│
├── tests/
│
├── pyproject.toml
├── wsgi.py
└── README.md
```

---

## Architecture

```text
                Client
                   │
                   ▼

             Authentication API
                   │

       ┌───────────┼───────────┐
       ▼                       ▼

   PostgreSQL              Sentry
       │
       ▼

  User Accounts
  Refresh Tokens
  OTP Codes
  Audit Records
```

---

## Database Tables

### users

Stores user account information.

| Column        | Description        |
| ------------- | ------------------ |
| id            | User identifier    |
| email         | User email         |
| password_hash | Hashed password    |
| status        | Account status     |
| created_at    | Creation timestamp |

---

### refresh_tokens

Stores active refresh tokens.

| Column     | Description      |
| ---------- | ---------------- |
| id         | Token identifier |
| user_id    | User reference   |
| token      | Refresh token    |
| expires_at | Expiration date  |

---

### otp_codes

Stores temporary verification codes.

| Column     | Description       |
| ---------- | ----------------- |
| id         | OTP identifier    |
| user_id    | User reference    |
| code       | Verification code |
| expires_at | Expiration date   |

---

### audit_logs

Stores security-related activities.

| Column     | Description      |
| ---------- | ---------------- |
| id         | Log identifier   |
| user_id    | User reference   |
| action     | Action performed |
| ip_address | Client IP        |
| created_at | Timestamp        |

---

## Environment Variables

### Application

```env
APP_ENV=development
SECRET_KEY=change-me
JWT_SECRET_KEY=change-me
```

### Database

```env
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres

DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5433/casham_auth_db
TEST_DATABASE_URL=postgresql+psycopg://postgres:postgres@localhost:5433/casham_auth_db_test
```

### Monitoring

```env
SENTRY_DSN=
```

---

## Running Locally

### Install Dependencies

```bash
uv sync
```

### Run Database Migrations

```bash
flask db upgrade
```

### Start Application

```bash
uv run gunicorn \
    --bind 0.0.0.0:5000 \
    --workers 2 \
    --threads 4 \
    wsgi:app
```

---

## Running with Docker

### Build

```bash
docker compose build
```

### Start

```bash
docker compose up
```

### View Logs

```bash
docker compose logs -f auth-service
```

---

## Database Migrations

Initialize migrations:

```bash
flask db init
```

Generate migration:

```bash
flask db migrate -m "create users table"
```

Apply migration:

```bash
flask db upgrade
```

Rollback migration:

```bash
flask db downgrade
```

---

## API Documentation

Swagger documentation is automatically generated through Flask-RESTX.

Available at:

```text
http://localhost:5000/
```

or through Nginx:

```text
http://localhost:8000/
```

---

## Testing

Run all tests:

```bash
uv run pytest
```

Verbose output:

```bash
uv run pytest -v
```

Coverage report:

```bash
uv run pytest --cov=src
```

Run inside Docker:

```bash
docker compose run --rm auth-service-test
```

---

## Logging

### Development

Logs are written to:

```text
application.log
```

### Docker / Production

Logs are written to:

```text
stdout
```

and can be viewed using:

```bash
docker logs auth-service
```

---

## Error Monitoring

Errors are monitored using Sentry.

Captured events include:

* Unhandled Exceptions
* Database Errors
* Security Events
* Critical Business Exceptions

---

## Security Principles

The Authentication Service follows several fintech security principles:

### Password Security

* Strong password policies
* Password hashing
* Password reset workflows

### Token Security

* JWT Access Tokens
* Refresh Token Rotation
* Token Expiration

### API Security

* Rate Limiting
* Input Validation
* Request Auditing

### Monitoring

* Audit Logs
* Login Tracking
* Suspicious Activity Detection

---

## Development Roadmap

### Phase 1

* User Registration
* Login
* JWT Authentication

### Phase 2

* Refresh Tokens
* Password Reset

### Phase 3

* Email Verification
* OTP Verification

### Phase 4

* Device Tracking
* Session Management

### Phase 5

* Two-Factor Authentication

### Phase 6

* Fraud Detection Rules

---

## Status

🚧 In Development

Current Focus:

* Flask Project Setup
* Docker Infrastructure
* PostgreSQL Integration
* Alembic Migrations
* Authentication Module

This README is structured like a real-world fintech microservice and should remain relevant as the authentication service grows.
