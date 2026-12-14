from fastapi import FastAPI, HTTPException

from donnees import RUCHES, SITES

app = FastAPI(title="API Ruches")


@app.get("/sante")
def sante() -> dict[str, str]:
    """Vérifie que le serveur répond."""
    return {"statut": "ok"}


@app.get("/sites")
def lister_sites():
    """Renvoie tous les sites."""
    return SITES


@app.get("/ruches")
def lister_ruches():
    """Renvoie toutes les ruches."""
    return RUCHES


@app.get("/ruches/{id}", responses={404: {"description": "Ruche introuvable"}})
def obtenir_ruche(id: str):
    """Recherche une ruche par identifiant, par exemple SN-CASA-014."""
    for ruche in RUCHES:
        if ruche["id"] == id:
            return ruche
    raise HTTPException(status_code=404, detail="Ruche introuvable")
