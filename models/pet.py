from enum import Enum
from uuid import UUID, uuid4
from datetime import datetime

from pydantic import BaseModel, Field

class Sex(str, Enum):
    male = "male"
    female = "female"


class PetBase(BaseModel):
    type: str = Field(description="Defines the type of pet.")
    name: str = Field(description="Name of the pet.")
    age: int = Field(gt=0, description="Age of the pet. Must be greater than zero.")
    sex: Sex | None = Field(description="Sex of the pet. must be one of 'male', 'female', or 'unknown'.")

    # Pydantic v2 style
    model_config = {
        "json_schema_extra": {
            "example": {
                "name": "Kitty",
                "type": "Cat",
                "age": 3,
                "sex": "female"
            }
        }
    }

class PetCreate(PetBase):
    pass

class PetUpdate(BaseModel):
    type: str | None = Field(None, description="Defines the type of pet.")
    name: str | None = Field(None, description="Name of the pet.")
    age: int | None = Field(None, gt=0, description="Age of the pet. Must be greater than zero.")
    sex: Sex | None = Field(None, description="Sex of the pet. must be one of 'male', 'female', or 'unknown'.")

class PetRead(PetBase):
    """Server representation returned to clients."""
    id: UUID = Field(
        default_factory=uuid4,
        description="Server-generated Pet ID"
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC)"
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC)"
    )