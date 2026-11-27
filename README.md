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

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Git
- Docker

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

## Running with Docker

CapitalLedger can be run using Docker without
installing Python or application dependencies locally.

### Build the image

```bash
docker build -t capital-ledger:0.1.0 .
```

### Start the container

```bash
docker run -d --name capital-ledger-api -p 127.0.0.1:8000:8000 capital-ledger:0.1.0
```

### Access the API

- Health: http://localhost:8000/health
- Information: http://localhost:8000/info
- Documentation: http://localhost:8000/docs

### View application logs

```bash
docker logs capital-ledger-api
```

### Stop the container

```bash
docker stop capital-ledger-api
```

### Restart the container

```bash
docker start capital-ledger-api
```

### Remove the container

```bash
docker rm capital-ledger-api
```

Stop the container before removing it.
