from fastapi import FastAPI, Form
from typing import Annotated

app2 = FastAPI() 

@app2.post("/register")
def register(
    id: Annotated[int, Form(...)] ,   
    name: Annotated[str, Form(...)]):
    return {"message": f"Welcome {name} to FutureTech!"}



