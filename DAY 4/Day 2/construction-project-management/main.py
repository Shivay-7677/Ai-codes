from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

import crud
import models
import schemas
from database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Construction Project Management System")


def find_project_or_404(db: Session, project_id: int):
    project = crud.get_project_by_id(db, project_id)
    if project is None:
        raise HTTPException(status_code=404, detail=f"Project with ID {project_id} not found")
    return project


@app.get("/")
def home():
    return {"message": "Construction Project Management System is running"}


@app.post("/projects", response_model=schemas.ProjectResponse, status_code=201)
def create_project(project_data: schemas.ProjectCreate, db: Session = Depends(get_db)):
    return crud.create_project(db, project_data)


@app.get("/projects", response_model=list[schemas.ProjectResponse])
def get_all_projects(db: Session = Depends(get_db)):
    return crud.get_all_projects(db)


@app.get("/projects/below-50", response_model=list[schemas.ProjectResponse])
def get_projects_below_50(db: Session = Depends(get_db)):
    return crud.get_projects_below_50(db)


@app.get("/projects/{project_id}", response_model=schemas.ProjectResponse)
def get_project(project_id: int, db: Session = Depends(get_db)):
    return find_project_or_404(db, project_id)


@app.put("/projects/{project_id}", response_model=schemas.ProjectResponse)
def update_project(project_id: int, project_data: schemas.ProjectUpdate, db: Session = Depends(get_db)):
    project = find_project_or_404(db, project_id)
    return crud.update_project(db, project, project_data)


@app.delete("/projects/{project_id}")
def delete_project(project_id: int, db: Session = Depends(get_db)):
    project = find_project_or_404(db, project_id)
    crud.delete_project(db, project)
    return {"message": f"Project with ID {project_id} deleted successfully"}
