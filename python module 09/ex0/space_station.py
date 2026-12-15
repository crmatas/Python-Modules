from pydantic import BaseModel, Field, ValidationError  # type: ignore
from datetime import datetime


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = Field(default=True)
    notes: str | None = Field(default=None, max_length=200)


def main() -> None:
    print("Space Station Data Validation")
    print("=" * 40)
    try:
        Valid_station = SpaceStation.model_validate({
            "station_id": "ISS001",
            "name": "International Space Station",
            "crew_size": 6,
            "power_level": 85.5,
            "oxygen_level": 92.3,
            "last_maintenance": "2024-03-15T10:30:00",
            "is_operational": True,
        })
        print("Valid Station Created:")
        print(f"ID: {Valid_station.station_id}")
        print(f"Name: {Valid_station.name}")
        print(f"Crew: {Valid_station.crew_size} people")
        print(f"Power: {Valid_station.power_level}%")
        print(f"Oxygen: {Valid_station.oxygen_level}%")
        status = "Operational" if Valid_station.is_operational else "Offline"
        print(f"Status: {status}")
    except ValidationError as e:
        print(f"Error creating valid Station {e}")

    print("")
    print("=" * 40)
    print("Expected validation error:")
    try:
        Valid_station = SpaceStation.model_validate({
            "station_id": "ISS001",
            "name": "International Space Station",
            "crew_size": 25,  # breaks restriction of lenght=20
            "power_level": 85.5,
            "oxygen_level": 92.3,
            "last_maintenance": "2024-03-15T10:30:00",
            "is_operational": True,
        })
    except ValidationError:
        print("Input should be less than or equal to 20")


if __name__ == "__main__":
    main()
