from pydantic import BaseModel, Field
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length= 50)
    crew_size: int = Field(..., min=1, max=20)
    power_level: float = Field(..., min=0.0, max=100.0)
    oxygen_level: float = Field(..., min=0.0, max=100.0)
    las_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)