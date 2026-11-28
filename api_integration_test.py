from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StrictFloat, StrictInt

from calculatrice import Calculatrice

app = FastAPI(title="Calculatrice API")

Nombre = StrictInt | StrictFloat


class DeuxOperandes(BaseModel):
    a: Nombre
    b: Nombre


class UnOperande(BaseModel):
    a: Nombre


def calculer(methode, *args):
    try:
        return {"resultat": methode(*args)}
    except (ValueError, ZeroDivisionError, OverflowError) as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/addition")
def addition(op: DeuxOperandes):
    return calculer(Calculatrice().addition, op.a, op.b)

@app.post("/soustraction")
def soustraction(op: DeuxOperandes):
    return calculer(Calculatrice().soustraction, op.a, op.b)

@app.post("/multiplication")
def multiplication(op: DeuxOperandes):
    return calculer(Calculatrice().multiplication, op.a, op.b)

@app.post("/division")
def division(op: DeuxOperandes):
    return calculer(Calculatrice().division, op.a, op.b)

@app.post("/puissance")
def puissance(op: DeuxOperandes):
    return calculer(Calculatrice().puissance, op.a, op.b)

@app.post("/racine_carree")
def racine_carree(op: UnOperande):
    return calculer(Calculatrice().racine_carree, op.a)
