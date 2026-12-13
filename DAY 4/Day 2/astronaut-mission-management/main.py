from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

import crud
import models
import schemas
from database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Astronaut Space Mission Management System")


def find_mission_or_404(db: Session, mission_id: int):
    mission = crud.get_mission_by_id(db, mission_id)
    if mission is None:
        raise HTTPException(status_code=404, detail=f"Mission with ID {mission_id} not found")
    return mission


@app.get("/")
def home():
    return {"message": "Astronaut Space Mission Management System is running"}


@app.post("/missions", response_model=schemas.MissionResponse, status_code=201)
def create_mission(mission_data: schemas.MissionCreate, db: Session = Depends(get_db)):
    return crud.create_mission(db, mission_data)


@app.get("/missions", response_model=list[schemas.MissionResponse])
def get_all_missions(db: Session = Depends(get_db)):
    return crud.get_all_missions(db)


@app.get("/missions/active", response_model=list[schemas.MissionResponse])
def get_active_missions(db: Session = Depends(get_db)):
    return crud.get_active_missions(db)


@app.get("/missions/{mission_id}", response_model=schemas.MissionResponse)
def get_mission(mission_id: int, db: Session = Depends(get_db)):
    return find_mission_or_404(db, mission_id)


@app.put("/missions/{mission_id}", response_model=schemas.MissionResponse)
def update_mission(mission_id: int, mission_data: schemas.MissionUpdate, db: Session = Depends(get_db)):
    mission = find_mission_or_404(db, mission_id)
    return crud.update_mission(db, mission, mission_data)


@app.delete("/missions/{mission_id}")
def delete_mission(mission_id: int, db: Session = Depends(get_db)):
    mission = find_mission_or_404(db, mission_id)
    crud.delete_mission(db, mission)
    return {"message": f"Mission with ID {mission_id} deleted successfully"}
