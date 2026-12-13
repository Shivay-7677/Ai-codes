from sqlalchemy.orm import Session

import models
import schemas


def create_mission(db: Session, mission_data: schemas.MissionCreate):
    new_mission = models.AstronautMission(
        astronaut_name=mission_data.astronaut_name,
        mission_name=mission_data.mission_name,
        destination=mission_data.destination,
        mission_duration=mission_data.mission_duration,
        mission_status=mission_data.mission_status,
    )
    db.add(new_mission)
    db.commit()
    db.refresh(new_mission)
    return new_mission


def get_all_missions(db: Session):
    return db.query(models.AstronautMission).all()


def get_mission_by_id(db: Session, mission_id: int):
    return db.query(models.AstronautMission).filter(models.AstronautMission.mission_id == mission_id).first()


def update_mission(db: Session, mission: models.AstronautMission, mission_data: schemas.MissionUpdate):
    if mission_data.astronaut_name is not None:
        mission.astronaut_name = mission_data.astronaut_name
    if mission_data.mission_name is not None:
        mission.mission_name = mission_data.mission_name
    if mission_data.destination is not None:
        mission.destination = mission_data.destination
    if mission_data.mission_duration is not None:
        mission.mission_duration = mission_data.mission_duration
    if mission_data.mission_status is not None:
        mission.mission_status = mission_data.mission_status
    db.commit()
    db.refresh(mission)
    return mission


def delete_mission(db: Session, mission: models.AstronautMission):
    db.delete(mission)
    db.commit()


def get_active_missions(db: Session):
    return db.query(models.AstronautMission).filter(models.AstronautMission.mission_status == "Active").all()
