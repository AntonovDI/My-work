from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI()

@app.get("/")
def hello() -> str:
    return 'Hello world'

@app.get('/health')
def check_status() -> Optional[dict]:
    return {'status': 'ok'}

@app.post('/predict')
def predict(number: dict) -> Optional[dict[str, int]]:
    val = number.get('x')
    if val is None:
        raise HTTPException(status_code=400, detail='Not found a number')
    return {'y': val * 2}

