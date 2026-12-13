from sqlalchemy import Column, Integer, String

from database import Base


class AstronautMission(Base):
    __tablename__ = "astronaut_missions"

    mission_id = Column(Integer, primary_key=True, index=True)
    astronaut_name = Column(String, nullable=False)
    mission_name = Column(String, nullable=False)
    destination = Column(String, nullable=False)
    mission_duration = Column(Integer, nullable=False)
    mission_status = Column(String, nullable=False, default="Planned")
