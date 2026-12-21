from fastapi import FastAPI

app = FastAPI(title="Ikayi")

@app.get("/health")
def health():
    return {"status": "ok"}