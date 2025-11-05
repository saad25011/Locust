from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class InputData(BaseModel):
    name: str
    age: int
    city: str
    salary: float

@app.post("/predict")
async def predict(data: InputData):
    if data.salary > 50000:
        category = "High income"
    else:
        category = "Low income"

    return {
        "message": f"Hello, {data.name} from {data.city}!",
        "age": data.age,
        "salary": data.salary,
        "prediction": category
    }
