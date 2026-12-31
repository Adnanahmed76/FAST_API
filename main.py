from fastapi import FastAPI

app=FastAPI()

#home Route
@app.get("/")
def home():
    return {"message to FastApi"}


#about route
@app.get("/about")
def about():
    return {"message":"This is About page"}

#users route
@app.get("/users")
def users():
    return {
        "users":["Adnan","ajay"]
    }
