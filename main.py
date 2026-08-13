from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

items = [] #remember that everytime you change something and the server restarts. the items list will be null

#Items in a ToDo List with 2 atributes, a Text(str) and a Boolean Is_Done
class Item(BaseModel):
    text: str = None
    is_done: bool = False


@app.get("/") #http get - "/" root directory
def root():
    return {"Hello" : "World"}


#ENDPOINT that add items to the list, Before Pydantic
#@app.post("/items")
#def create_item(item: str): # QUERY PARAMETER
#    items.append(item)
#    return items

@app.post("/items")
def create_item(item: Item): # QUERY PARAMETER
    items.append(item)
    return items

@app.get("/items")
def list_items(limit: int = 10):
    return items[0:limit]
    #FastAPI is smart enough to understand and convert the type of parameter
    #if you put something like limit 3, its going to return the first 3 items of the list

#Before Pydantic
#ENDPOINT that GETs items from the index of the list, BEFORE HTTP EXCEPTION
#@app.get("/items/{item_id}")
#def get_item(item_id: int) -> str:
#    item = items[item_id]
#    return item

#ENDPOINT that GETs items from the index of the list, AFTER HTTP EXCEPTION
#@app.get("/items/{item_id}")
#def get_item(item_id: int) -> str:
#    if item_id < len(items):
#        return items[item_id]
#    else:
#        raise HTTPException(status_code=404, detail=f"Item {item_id} not found") #Simple and direct


#After Pydantic
@app.get("/items/{item_id}")
def get_item(item_id: int) -> Item:
    if item_id < len(items):
        return items[item_id]
    else:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found") #Simple and direct