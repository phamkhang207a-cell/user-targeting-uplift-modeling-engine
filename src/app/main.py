"""FastAPI scoring service scaffold.

Only a health endpoint exists until Checkpoint 4, when the trained uplift
model and budget policy are wired in. No score is served before then.
"""

from fastapi import FastAPI

app = FastAPI(title="Uplift Modeling Engine", version="0.1.0")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "model_loaded": False}
