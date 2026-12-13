from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class MissionCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    astronaut_name: str = Field(min_length=1, max_length=100)
    mission_name: str = Field(min_length=1, max_length=100)
    destination: str = Field(min_length=1, max_length=100)
    mission_duration: int = Field(gt=0)
    mission_status: Literal["Planned", "Active", "Completed"] = "Planned"


class MissionUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    astronaut_name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    mission_name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    destination: Optional[str] = Field(default=None, min_length=1, max_length=100)
    mission_duration: Optional[int] = Field(default=None, gt=0)
    mission_status: Optional[Literal["Planned", "Active", "Completed"]] = None


class MissionResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    mission_id: int
    astronaut_name: str
    mission_name: str
    destination: str
    mission_duration: int
    mission_status: str
