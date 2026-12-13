from datetime import datetime
from enum import Enum
from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_lenght=5, max_length=15),
    timestamp: datetime,
    location: str = Field(min_lenght=3, max_lenght=100),
    contact_type: ContactType,
    signal_strenght: float = Field(ge=0.0, le=10.0),
    duration_minutes: int = Field(ge=1, le=1440),
    witness_count: int = Field(ge=1, le=100),
    message_received: str = Field(min_lenght=0, max_lenght=500),
    is_verified: bool = Field(default=False),

    @model_validator(mode="after")
    def validate_contact_id(self) -> AlienContact:
        if not self.contact_id.startwith("AC"):
            raise ValidationError

    @model_validator(mode="ater")
    def verified_contact_reports(self) -> AlienContact:
        

