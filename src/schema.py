from pydantic import BaseModel

class AdultRequest(BaseModel):
    age: int
    workclass: str
    education: str
    occupation: str
    hours_per_week: int