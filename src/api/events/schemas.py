from pydantic import BaseModel
from typing import List, Optional

class EventCreateSchema(BaseModel):
    page: str

class EventUpdateSchema(BaseModel):
    description: str

class EventSchema(BaseModel):
    id: int
    page: Optional[str] = ""
    description: Optional[str] = ""

class EventListSchema(BaseModel):
    results: List[EventSchema]
    count: int