from fastapi import FastAPI
from pydantic import BaseModel

class User(BaseModel):
    name:str
    age:int

app=FastAPI()

#post methods
@app.post("/create-users")
def create_users(users:User):
    return {
        "message":"user created successfully",
        "data":users
    }

