# CapitalLedger

An investment management and financial intelligence
platform built with Python and FastAPI.

## Overview

CapitalLedger is designed to support investment
management, financial performance calculations,
data ingestion, forecasting, and investor reporting.

## Current Features

- FastAPI backend
- Service health endpoint
- Application information endpoint
- Interactive API documentation
- Containerized application infrastructure
- PostgreSQL relational database
- Multi-container orchestration with Docker Compose
- Persistent database storage using Docker volumes
- Environment-based configuration

## Technology Stack

- Python 3.13
- FastAPI
- Uvicorn
- PostgreSQL 17
- Docker
- Docker Compose
- Git & GitHub

## Local Development

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment (Windows PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Start the development server:

```bash
python -m uvicorn backend.app.main:app --reload
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /health | Service health |
| GET | /info | Application information |
| GET | /docs | Interactive API documentation |

## Project Status

Under active development.

## Running with Docker Compose

CapitalLedger uses Docker Compose to manage its
FastAPI backend and PostgreSQL database.

### Configure environment variables

Copy `.env.example` to `.env` and configure
your local database credentials.

### Start the application

```bash
docker compose up -d --build
```

### Verify service status

```bash
docker compose ps
```

### Access PostgreSQL

```bash
docker compose exec db psql -U capital_admin -d capital_ledger
```

### Stop the application

```bash
docker compose down
```

Database records persist across container restarts
and recreation through a named Docker volume.

Do not use `docker compose down -v` unless you
intentionally want to remove the database volume.
