from fastapi import FastAPI

app = FastAPI(title="Brewprint API")


@app.get("/")
def read_root() -> dict[str, str]:
    return {"message": "Brewprint API is running"}
