''' Pydantic uses type hints for data type validation and Field() for additional value constraints, 
reducing the need to write custom validation logic manually. '''


# Import BaseModel to define Pydantic models/schemas
# Import Field to apply value constraints (gt, lt, min_length, etc.)
from pydantic import BaseModel, Field

# Import date to validate and convert date values
from datetime import date

# Import List to define list data types
# Import Literal to restrict values to predefined choices
# Import Optional to make fields optional
from typing import List, Literal, Optional


# Define schema using Pydantic
class AdditionSchema(BaseModel):

    # Data type validation: Ensures No1 is an integer
    No1: int

    # Data type + Value validation: No2 must be an integer greater than 0
    No2: int = Field(gt=0)

    # Data type validation: Converts valid date input into date format
    order_date: date

    # Data type validation: Ensures product_name is a list of strings
    product_name: List[str]

    # Value validation: Only allows Electronics or Furniture; optional field
    category: Optional[Literal["Electronics", "Furniture"]] = None


# Create object: Pydantic automatically validates input data
Validate_Data = AdditionSchema(
    No1=10,
    No2=20,
    order_date="2026-12-24",
    product_name=["Laptop", "Mobile"],
    category="Electronics"
)

# Access validated data
print(
    Validate_Data.No1,
    Validate_Data.No2,
    Validate_Data.order_date,
    Validate_Data.product_name,
    Validate_Data.category
)