"""HTTP entry point for the ARUVEX Research Bot service."""

from fastapi import FastAPI

from app.config import settings

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="A multi-source research assistant with evidence verification.",
)


@app.get("/health", tags=["system"])
async def health() -> dict[str, str]:
    """Return a minimal liveness response; no external dependencies are checked yet."""
    return {"status": "ok", "service": "aruvex-research-bot"}
