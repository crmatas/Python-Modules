from datetime import datetime
from enum import Enum
from pydantic import (  # type: ignore
    BaseModel, Field,
    ValidationError,
    model_validator
    )


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str = Field(min_length=0, max_length=500)
    is_verified: bool = Field(default=False)

    @model_validator(mode="after")
    def validate_contact_rules(self) -> "AlienContact":
        # 1. Contact ID must start with "AC" (Alien Contact).
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")

        # 2. Physical contact reports must be verified.
        if self.contact_type == ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact reports must be verified")

        # 3. Telepathic contact requires at least 3 witnesses.
        if (
            self.contact_type == ContactType.TELEPATHIC
            and self.witness_count < 3
        ):
            raise ValueError("Telepatic contact requires at least 3 witnesses")

        # 4. Strong signals (>7.0) should include received messages.abs
        if (self.signal_strength > 7.0 and not self.message_received):
            raise ValueError(
                "Strong signals (> 7.0) must include a received message"
            )
        return self


def main() -> None:
    print("Alien Contact Log Validation")
    print("=" * 40)
    try:
        valid_contact = AlienContact.model_validate({
            "contact_id": "AC_2024_001",
            "timestamp": "2024-03-15T22:00:00",
            "contact_type": "radio",
            "location": "Area 51, Nevada",
            "signal_strength": 8.6,
            "duration_minutes": 45,
            "witness_count": 5,
            "message_received": "Greetings from Zeta Raticuli",
            "is_verified": True,
        })
        print("Valid contact report:")
        print(f"ID: {valid_contact.contact_id}")
        print(f"Type: {valid_contact.contact_type}")
        print(f"Location: {valid_contact.location}")
        print(f"Signal: {valid_contact.signal_strength}")
        print(f"Duration: {valid_contact.duration_minutes} minutes")
        print(f"Witnesses: {valid_contact.witness_count}")
        print(f"Message: {valid_contact.message_received}")

    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])

    print("")
    print("=" * 40)
    print("Expected validation error:")
    try:
        AlienContact.model_validate({
            "contact_id": "AC_2024_001",
            "timestamp": "2024-03-15T22:00:00",
            "contact_type": "telepathic",
            "location": "Area 51, Nevada",
            "signal_strength": 8.6,
            "duration_minutes": 45,
            "witness_count": 1,
            "message_received": "Greetings from Zeta Raticuli",
            "is_verified": True,
        })
    except ValidationError as e:
        for error in e.errors():
            print(error["msg"])


if __name__ == "__main__":
    main()
