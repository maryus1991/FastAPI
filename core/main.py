from fastapi import FastAPI, HTTPException,status, Query, Path, Form, Body, File, UploadFile, APIRouter
from fastapi.responses import JSONResponse
from typing import Optional, Annotated, List
from contextlib import asynccontextmanager
import random


@asynccontextmanager
async def lifespan (app : FastAPI):
    print( "\t", 123)
    yield
    print(456)


app = FastAPI(lifespan=lifespan, debug=True)

names_db = [
    {
        "id": 1,
        "name": "ali"
    },
    {
        "id": 2,
        "name": "maryam"
    },
    {
        "id": 3,
        "name": "arousha"
    },
]


@app.get("/names")
def names_list(search: Annotated[str, Query()] = None ):
    result = names_db
    if search:
        result = [name for name in names_db if search.lower() in name["name"].lower()]
    return JSONResponse(content=result,status_code=status.HTTP_200_OK)

@app.get("/names/{item_id}")
def names_detail(item_id: int ):
    for name in names_db:
        if name["id"] == item_id:
            return JSONResponse(content=name, status_code=status.HTTP_200_OK)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Name not found")

@app.post("/names")
def names_create(name: Annotated[str, Body(embed=True)], age: Annotated[int, Body()]):
    new_name = {"id": random.randint(1,1000), "name": name}
    names_db.append(new_name)
    return JSONResponse(content=new_name, status_code=status.HTTP_201_CREATED)

@app.put("/names/{item_id}")
def names_update(item_id: int , name: str | None = Query(default=None)):
    for n in names_db:
        if n["id"] == item_id:
            n["name"] = name
            return JSONResponse(content={"message": f"Name with ID {item_id} updated successfully"}, status_code=status.HTTP_200_OK)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Name not found")

@app.delete("/names/{item_id}")
def names_delete(item_id: int):
    for i, n in enumerate(names_db):
        if n["id"] == item_id:
            del names_db[i]
            return JSONResponse(content={"message": f"Name with ID {item_id} deleted successfully"}, status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Name not found")


@app.post("/upload-file")
async def uplaod_file(file: List[UploadFile] ):
    print(file)
    print(dir(file))
    return {"file-size": dir(file)}