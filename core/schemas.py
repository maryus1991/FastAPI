from pydantic import BaseModel, Field


class BaseCostsSchema(BaseModel):
    amount: int =  Field(ge=0)
    description: str= Field(max_length=250, min_length=0)


class ConstsCreateSchema(BaseCostsSchema):
    pass

class ConstsUpdateSchema(BaseCostsSchema):
    pass

class ConstsListSchema(BaseCostsSchema):
    id : int 

class ConstsDetailSchema(BaseCostsSchema):
    id : int 
    message : str 