from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

def add(a: float, b: float) -> float:
    return a + b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return a / b

app = FastAPI(title="Rack-BackEnd API")


class CalcRequest(BaseModel):
    a: float
    b: float


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/calc/add")
def calc_add(payload: CalcRequest) -> dict[str, float]:
    return {"result": add(payload.a, payload.b)}


@app.post("/calc/divide")
def calc_divide(payload: CalcRequest) -> dict[str, float]:
    try:
        return {"result": divide(payload.a, payload.b)}
    except ZeroDivisionError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc