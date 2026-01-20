from typing import List

from pydantic import BaseModel
from enums import FuelType

class CarSchema(BaseModel):
    id_car: int
    brand: str
    model: str
    price: float
    fuel_type: FuelType

class GridRequest(BaseModel):
    startRow: int
    endRow: int
    sortModel: List[dict] = []
    filterModel: dict = {}
    
class GridResponseData(BaseModel):
    rows: List[CarSchema]
    total: int