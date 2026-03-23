from fastapi import FastAPI

app = FastAPI(title="home-lens")


@app.get("/health")
def health():
    return {"status": "ok"}
