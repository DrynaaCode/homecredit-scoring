from fastapi import FastAPI

app = FastAPI(title="HomeCredit Scoring API (minimal)")

@app.get("/health")
def health():
    return {"status": "ok"}
