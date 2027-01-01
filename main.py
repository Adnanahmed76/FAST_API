from fastapi import FastAPI

app=FastAPI()

#home Route
@app.get("/users")
def get_users(name:str=None):
    return {"Name":name}

@app.get("/product")
def get_users(limit:int=10):
    return {
        "limit":limit
    }
#multiple params
@app.get("/items")
def users(name:str=None, price:int=0):
    return {
        "name":name,
        "price":price
    }

