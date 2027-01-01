from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

todos=[]

class Todo(BaseModel):
    id:int
    title:str
    completed:bool


@app.post("/create_todo")
def create_todo(todo:Todo):
    todos.append(todo)
    return {
        "message":"Todo created successfully",
            "data":todo
            }


@app.get("/get_todos/{todo_id}")
def get_todos(todo_id:int):
    for todo in todos:
        if todo.id==todo_id:
            return {
                "message":"Todo found",
                "data":todo
            }
    return {
        "message":"Todo not found"
    }


@app.put("/todos/{todo_id}")
def update_todo(todo_id:int,updated_todo:Todo):
    for index,todo in enumerate(todos):
        if todo.id==todo_id:
            todos[index]=updated_todo
            return {
                "message":"Todo updated successfully",
                "data":updated_todo
            }
    return {

        "message":"Todo not found"
    }