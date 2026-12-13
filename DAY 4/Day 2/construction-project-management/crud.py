from sqlalchemy.orm import Session

import models
import schemas


def create_project(db: Session, project_data: schemas.ProjectCreate):
    new_project = models.ConstructionProject(
        project_name=project_data.project_name,
        location=project_data.location,
        project_manager=project_data.project_manager,
        budget=project_data.budget,
        completion_percentage=project_data.completion_percentage,
    )
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    return new_project


def get_all_projects(db: Session):
    return db.query(models.ConstructionProject).all()


def get_project_by_id(db: Session, project_id: int):
    return db.query(models.ConstructionProject).filter(models.ConstructionProject.project_id == project_id).first()


def update_project(db: Session, project: models.ConstructionProject, project_data: schemas.ProjectUpdate):
    if project_data.project_name is not None:
        project.project_name = project_data.project_name
    if project_data.location is not None:
        project.location = project_data.location
    if project_data.project_manager is not None:
        project.project_manager = project_data.project_manager
    if project_data.budget is not None:
        project.budget = project_data.budget
    if project_data.completion_percentage is not None:
        project.completion_percentage = project_data.completion_percentage
    db.commit()
    db.refresh(project)
    return project


def delete_project(db: Session, project: models.ConstructionProject):
    db.delete(project)
    db.commit()


def get_projects_below_50(db: Session):
    return db.query(models.ConstructionProject).filter(models.ConstructionProject.completion_percentage < 50).all()
