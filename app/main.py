from fastapi import FastAPI

app = FastAPI(title="API Ruches")


@app.get("/sante")
def sante() -> dict[str, str]:
    """Vérifie que le serveur répond."""
    return {"statut": "ok"}
