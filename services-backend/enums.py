from enum import Enum

class FuelType(str, Enum):
    Gasoline = "Gasoline"
    Diesel = "Diesel"
    Electric = "Electric"