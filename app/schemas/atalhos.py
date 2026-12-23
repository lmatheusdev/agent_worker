from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, HttpUrl


class AtalhoCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=120
    )

    link: HttpUrl

    card: str = Field(
        min_length=1,
        max_length=80
    )


class AtalhoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    name: str
    link: str
    card: str
    created_at: datetime