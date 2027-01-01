from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

users=[]

class User(BaseModel):
    name:str
    age:int


@app.post("/user")
def create_user(user:User):
    users.append(user)
    return {
"message":"User created successfully",
"data":user
    }


@app.put("/user/{user_id}")
def updated_user(user_id:int,user:User,notify:bool=False):
    if  user_id< len(users):
        user[user_id]=users
        return {
            "message":"User Updated",
            "notify":notify,
            "data":user
        }
    return {
        "error":"User not found"
    }
