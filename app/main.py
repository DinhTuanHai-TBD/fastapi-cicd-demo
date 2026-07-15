"""A small FastAPI application used for the Docker lab."""

from fastapi import FastAPI, HTTPException

app = FastAPI(title="CI/CD Demo App", version="1.0.0")


@app.get("/")
def read_root() -> dict[str, str]:
    """Return a greeting from the application."""
    return {"message": "Hello DevOps! App đang chạy."}


@app.get("/health")
def health_check() -> dict[str, str]:
    """Health endpoint for Docker, monitoring, and load balancers."""
    return {"status": "ok"}


@app.get("/add")
def add(a: float, b: float) -> dict[str, float]:
    """Add two query-string numbers."""
    return {"a": a, "b": b, "result": a + b}


@app.get("/divide")
def divide(a: float, b: float) -> dict[str, float]:
    """Divide two numbers, returning a client error for division by zero."""
    if b == 0:
        raise HTTPException(status_code=400, detail="Không thể chia cho 0")
    return {"a": a, "b": b, "result": a / b}
