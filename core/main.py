from typing import Annotated, List

from fastapi import FastAPI, APIRouter, Form, status, Path, HTTPException
from fastapi.responses import JSONResponse, Response

from .schemas import BaseCostsSchema, ConstsCreateSchema, ConstsListSchema, ConstsDetailSchema, ConstsUpdateSchema



costs = [
         {"id":0, "amount": 123, "description": "test"},
         {"id":1, "amount": 123, "description": "test"},
         {"id":2, "amount": 123, "description": "test"},
]

app = FastAPI()


def generate_id() -> int:
    return int(len(costs)) + 1


@app.get("/", response_model=List[ConstsListSchema], status_code=status.HTTP_200_OK)
def list() -> Response:
    return costs


@app.post("/", response_model=ConstsDetailSchema, status_code=status.HTTP_201_CREATED)
def create( 
        item: ConstsCreateSchema 
    ) -> Response:
    
    data = {"id": generate_id(), **item.model_dump()}
    costs.append(data)
    data.update({"message": "item added successfully"})
    return data    


@app.get("/{id}", response_model=ConstsDetailSchema, status_code=status.HTTP_200_OK)
def retrieve(id:Annotated[int, Path],  ) -> Response:
    try:
        return {**costs[id], "message": "Item retrieved successfully"} 
    except Exception as E:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found" + str(E))


@app.put("/{id}", response_model=ConstsDetailSchema, status_code=status.HTTP_200_OK)
def update(
        id:Annotated[int, Path], 
        item: ConstsUpdateSchema
    ) -> Response:

    try:
        data = costs[id]
        data["amount"] = item.amount
        data["description"] = item.description
        costs[id] = data
        return {**data, "message": "item has been updated"}
    
    except Exception as E :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found or invalid data has been sent | ERROR :‌" + str(E))
    

@app.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete( id:Annotated[int, Path] ) -> Response:
    try:
        del costs[id]
        return 
    except Exception as E:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found"+str(E))





 

