# Casham

🚀 **Casham** is a fintech platform built using a microservices architecture. The project is designed as a learning and portfolio platform for modern financial technology systems while following real-world engineering practices used in digital wallet and payment companies.

The goal is to build a secure, scalable, and reliable payment ecosystem that supports digital wallets, money transfers, merchant payments, notifications, reporting, and auditing.

---

## Vision

Casham aims to simulate the core backend systems used by modern fintech companies such as:

* PaySika
* Chipper Cash
* Wave
* Orange Money
* MTN Mobile Money

The project focuses on backend engineering rather than frontend design.

Key areas of focus include:

* API Design
* Microservices Architecture
* Security
* Transactions
* Double-Entry Accounting
* Reliability
* Scalability
* Testing
* DevOps
* Cloud Deployment

---

## Architecture

```text
                Frontend (React)
                        │
                        ▼
                  API Gateway
                        │
        ┌───────────────┼───────────────┐
        ▼               ▼               ▼

 Authentication     Wallet Service   Transaction Service
     Service

        ▼               ▼               ▼

      PostgreSQL     PostgreSQL      PostgreSQL

                        │
                        ▼

                  Ledger Service

                        │

        ┌───────────────┼───────────────┐
        ▼               ▼               ▼

 Notification      Reporting       Audit Service
    Service          Service

                        │
                        ▼

                      Redis
                        │
                        ▼

                      Celery
```

---

## Technology Stack

### Backend

* Python 3.12+
* Flask 3.x
* Flask-RESTX
* SQLAlchemy
* Flask-Migrate (Alembic)
* PostgreSQL
* Redis
* Celery
* Gunicorn

### Testing

* Pytest
* Pytest-Cov

### DevOps

* Docker
* Docker Compose
* Nginx

### Monitoring

* Sentry

### Frontend (Future)

* React
* TypeScript

---

## Microservices

Casham is composed of independent services.

### 1. Authentication Service

Responsibilities:

* User Registration
* Login
* JWT Authentication
* Refresh Tokens
* Password Reset
* Email Verification
* OTP Verification
* Session Management

### 2. Wallet Service

Responsibilities:

* Wallet Creation
* Balance Management
* Wallet Limits
* Wallet Freezing
* Wallet Status Management

### 3. Transaction Service

Responsibilities:

* Wallet Transfers
* Deposits
* Withdrawals
* Scheduled Payments
* Recurring Payments
* Transaction Reversals

### 4. Merchant Service

Responsibilities:

* Merchant Registration
* Merchant Wallets
* QR Payments
* Merchant Settlement

### 5. Notification Service

Responsibilities:

* Email Notifications
* SMS Notifications
* Push Notifications

### 6. Reporting Service

Responsibilities:

* Account Statements
* Monthly Reports
* CSV Exports
* PDF Exports

### 7. Audit Service

Responsibilities:

* Activity Logging
* Compliance Records
* Security Auditing

### 8. Admin Service

Responsibilities:

* User Management
* Merchant Management
* Operational Monitoring
* Fraud Review

---

## Core Fintech Concepts

### Double-Entry Ledger

Casham uses a double-entry accounting system.

Every movement of money creates matching debit and credit entries.

Example:

```text
Wallet A  -> Debit 5000
Wallet B  -> Credit 5000
```

Wallet balances should be derived from ledger entries rather than trusted directly.

---

### Idempotency

To prevent duplicate transactions:

```http
Idempotency-Key: abc123
```

A request processed once should never be processed twice.

---

### Transaction Safety

Features include:

* Database Transactions
* Row Locking (`SELECT FOR UPDATE`)
* Transaction Reversals
* Audit Trails

---

## Development Principles

### Security First

* JWT Authentication
* Refresh Tokens
* Password Hashing
* OTP Verification
* Rate Limiting
* Device Tracking

### Reliability

* Background Processing
* Retry Mechanisms
* Transaction Rollbacks

### Scalability

* Stateless APIs
* Redis Caching
* Message Queues
* Horizontal Scaling

---

## Project Structure

Authentication Service Example:

```text
auth-service/

├── src/
│   ├── api/
│   ├── core/
│   │   ├── extensions.py
│   │   ├── exceptions.py
│   │   └── logging.py
│   │
│   ├── config/
│   │   ├── base.py
│   │   ├── dev.py
│   │   ├── prod.py
│   │   └── test.py
│   │
│   ├── modules/
│   │   └── auth/
│   │       ├── models.py
│   │       ├── services.py
│   │       ├── schemas.py
│   │       └── routes.py
│   │
│   └── app.py
│
├── migrations/
├── tests/
├── docker/
├── pyproject.toml
├── wsgi.py
└── README.md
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

### Start the Application

```bash
uv run gunicorn \
    --bind 0.0.0.0:5000 \
    --workers 2 \
    --threads 4 \
    wsgi:app
```

---

## Running with Docker

Build:

```bash
docker compose build
```

Start:

```bash
docker compose up
```

View Logs:

```bash
docker compose logs -f auth-service
```

---

## Running Tests

Run all tests:

```bash
uv run pytest
```

Run coverage:

```bash
uv run pytest --cov=src
```

Run tests inside Docker:

```bash
docker compose run --rm auth-service-test
```

---

## Roadmap

### Phase 1

* Authentication Service
* User Management
* Wallet Management

### Phase 2

* Transfers
* Transactions
* Double-Entry Ledger

### Phase 3

* Redis
* Celery
* Notifications

### Phase 4

* Merchant Payments
* QR Payments

### Phase 5

* Audit Logs
* Reporting

### Phase 6

* Webhooks
* Fraud Detection
* Rate Limiting

---

## Learning Objectives

By completing Casham, contributors will gain practical experience with:

* Flask Microservices
* REST API Design
* PostgreSQL
* SQLAlchemy
* Alembic Migrations
* Docker
* Testing Strategies
* Background Processing
* Distributed Systems
* Fintech Architecture
* Payment Systems
* Accounting Principles
* Security Best Practices

---

## Status

🚧 Active Development

Current Service:

* Authentication Service (In Progress)

This README is written as if Casham is a real fintech startup project and should scale well as you add the Wallet, Transaction, Ledger, Merchant, and Notification services.
