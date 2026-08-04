from fastapi import FastAPI, APIRouter, Form, status, Path, HTTPException
from fastapi.responses import JSONResponse, Response
from typing import Annotated
 


class User:
    costs = {
         1: {"amount": 123, "description": "test"},
         2: {"amount": 123, "description": "test"},
         0: {"amount": 123, "description": "test"}
    }


    @classmethod
    def router(cls, prefix="") -> APIRouter:
        
        router = APIRouter(prefix=prefix)
        router.add_api_route("/", cls.list, methods=['GET'])
        router.add_api_route("/", cls.create, methods=['POST'])

        router.add_api_route("/{id}", cls.retrieve, methods=['GET'])
        router.add_api_route("/{id}", cls.update, methods=['PUT'])
        router.add_api_route("/{id}", cls.delete, methods=['DELETE'])


        return router


    @classmethod
    def generate_id(cls) -> int:
        return int(max(cls.costs)) + 1

    @classmethod
    def list(cls) -> Response:
        return JSONResponse(cls.costs, status_code=status.HTTP_200_OK)

    @classmethod
    def create(cls, 
            amount: Annotated[int, Form(gt=0, le=10_000_000) ], 
            description: Annotated[str, Form(max_length=250)] = None 
        ) -> Response:
        
        data = { cls.generate_id(): {"amount":amount, "description":description}}
        cls.costs.update(data)
        data.update({"message": "item added successfully"})
        return JSONResponse(data, status_code=status.HTTP_201_CREATED)    


    @classmethod
    def retrieve(cls, id:Annotated[int, Path] ) -> Response:
        try:
            return JSONResponse(cls.costs[id], status_code=status.HTTP_200_OK)
        except Exception :
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found")


    @classmethod
    def delete(cls, id:Annotated[int, Path] ) -> Response:
        try:
            del cls.costs[id]
            return Response(status_code=status.HTTP_204_NO_CONTENT)
        except Exception as E:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found"+str(E))


    @classmethod
    def update(cls, id:Annotated[int, Path], 
            amount: Annotated[int, Form(ge=0)] = None ,  
            description: Annotated[str, Form(max_length=250)] = None
        ) -> Response:

        try:
            data = cls.costs[id]
           
            if amount is not None :
                data["amount"] = amount
                cls.costs[id] = data

            if description:
                data["description"] = description
                cls.costs[id] = data

            return JSONResponse({**data, "mesage": "item has been updated", "id": id} , status_code=status.HTTP_202_ACCEPTED)
        
        except Exception as E :
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found or invalid data has been sent | ERROR :‌" + str(E))


class User:
    def __init__(self, router):
        self.router = router
        self.costs = {
            1: {"amount": 123, "description": "test"},
            2: {"amount": 123, "description": "test"},
            0: {"amount": 123, "description": "test"}
        }

    def routers(self) :
        self.router.add_api_route("/", self.list, methods=['GET'])
        self.router.add_api_route("/", self.create, methods=['POST'])
        self.router.add_api_route("/{id}", self.retrieve, methods=['GET'])
        self.router.add_api_route("/{id}", self.update, methods=['PUT'])
        self.router.add_api_route("/{id}", self.delete, methods=['DELETE'])

        self.costs = {
            1: {"amount": 123, "description": "test"},
            2: {"amount": 123, "description": "test"},
            0: {"amount": 123, "description": "test"}
        }   

        return self.router

 
    def generate_id(self) -> int:
        return int(max(self.costs)) + 1

 
    def list(self) -> Response:
        return JSONResponse(self.costs, status_code=status.HTTP_200_OK)

 
    def create(self, 
            amount: Annotated[int, Form(gt=0, le=10_000_000) ], 
            description: Annotated[str, Form(max_length=250)] = None 
        ) -> Response:
        
        data = { self.generate_id(): {"amount":amount, "description":description}}
        self.costs.update(data)
        data.update({"message": "item added successfully"})
        return JSONResponse(data, status_code=status.HTTP_201_CREATED)    


 
    def retrieve(self, id:Annotated[int, Path] ) -> Response:
        try:
            return JSONResponse(self.costs[id], status_code=status.HTTP_200_OK)
        except Exception :
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found")


 
    def delete(self, id:Annotated[int, Path] ) -> Response:
        try:
            del self.costs[id]
            return Response(status_code=status.HTTP_204_NO_CONTENT)
        except Exception as E:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found"+str(E))

 
    def update(self, id:Annotated[int, Path], 
            amount: Annotated[int, Form(ge=0)] = None ,  
            description: Annotated[str, Form(max_length=250)] = None
        ) -> Response:

        try:
            data = self.costs[id]
           
            if amount is not None :
                data["amount"] = amount
                self.costs[id] = data

            if description:
                data["description"] = description
                self.costs[id] = data

            return JSONResponse({**data, "mesage": "item has been updated", "id": id} , status_code=status.HTTP_202_ACCEPTED)
        
        except Exception as E :
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="ID not found or invalid data has been sent | ERROR :‌" + str(E))



app = FastAPI()
app.include_router(User(APIRouter()).routers(), prefix="/costs")