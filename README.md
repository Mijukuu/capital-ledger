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
