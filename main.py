from fastapi import FastAPI,status,HTTPException
from pydantic import BaseModel

app=FastAPI()

@app.post("/created_user",status_code=status.HTTP_201_CREATED)
def create_user():
    return {
        "message":"User created successfully"
    }

@app.get("/user",status_code=status.HTTP_200_OK)
def get_user():
    return{
        "status":"Success",
        "message":"User Fetched",
        "data":{
            "name":"Adnan",
            "age":29,
            "email":"adnanahmed594@gmail.com"
        }
    }

@app.get("/user/{user_id}",status_code=status.HTTP_200_OK)
def get_user_by_id(user_id:int):
    if user_id!=1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User Not found"
        )
    return {
        "id":1,
        "name":"Mohit"
    }