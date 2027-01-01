from fastapi import FastAPI

app=FastAPI()

#home Route
@app.get("/users")
def get_users(name:str=None):
    return {"Name":name}
