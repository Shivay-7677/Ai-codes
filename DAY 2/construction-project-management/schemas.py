from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ProjectCreate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    project_name: str = Field(min_length=1, max_length=100)
    location: str = Field(min_length=1, max_length=100)
    project_manager: str = Field(min_length=1, max_length=100)
    budget: float = Field(gt=0)
    completion_percentage: int = Field(default=0, ge=0, le=100)


class ProjectUpdate(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    project_name: Optional[str] = Field(default=None, min_length=1, max_length=100)
    location: Optional[str] = Field(default=None, min_length=1, max_length=100)
    project_manager: Optional[str] = Field(default=None, min_length=1, max_length=100)
    budget: Optional[float] = Field(default=None, gt=0)
    completion_percentage: Optional[int] = Field(default=None, ge=0, le=100)


class ProjectResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    project_id: int
    project_name: str
    location: str
    project_manager: str
    budget: float
    completion_percentage: int
