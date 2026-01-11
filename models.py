from pydantic import BaseModel



class Product(BaseModel):
    #format of the data 
    id:int
    name:str
    description:str
    price:float
    quantity:int