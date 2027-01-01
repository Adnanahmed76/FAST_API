from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Users(BaseModel):
    name:str
    email:str
    age:int


#@app.post("/create_users")
#def create_users(user:Users):
#   return {
#        "message":"User created successfully",
#       "data":user
#    }

class Address(BaseModel):
    city:str
    pincode:int


class User(BaseModel):
    name:str
    age:int
    address:Address


@app.post("/create_use")
def create_use(user:User):
    return user