from fastapi import FastAPI

app = FastAPI(
    title="CapitalLedger",
    version="0.1.0"
)

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "capital-ledger"
    }

@app.get("/info")
def information():
    return {
        "name": "CapitalLedger",
        "version": "0.1.0",
        "description": "Investment management platform"
    }


