from fastapi import FastAPI

app = FastAPI()

@app.get("/health")
def health():
    return {"msg":"Backend is Running"}