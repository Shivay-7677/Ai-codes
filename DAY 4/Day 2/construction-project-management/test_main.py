from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import Base, get_db
from main import app

test_engine = create_engine("sqlite:///./test_construction_projects.db", connect_args={"check_same_thread": False})
TestSession = sessionmaker(bind=test_engine, autoflush=False)


def get_test_db():
    db = TestSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = get_test_db
client = TestClient(app)


def reset_database():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)


def sample_project(budget=2500000.0, completion=20):
    return {
        "project_name": "City Mall",
        "location": "Pune",
        "project_manager": "Ravi Kumar",
        "budget": budget,
        "completion_percentage": completion,
    }


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_create_project():
    reset_database()
    response = client.post("/projects", json=sample_project())
    assert response.status_code == 201
    data = response.json()
    assert data["project_id"] == 1
    assert data["project_name"] == "City Mall"
    assert data["budget"] == 2500000.0


def test_completion_defaults_to_zero():
    reset_database()
    project = sample_project()
    del project["completion_percentage"]
    response = client.post("/projects", json=project)
    assert response.status_code == 201
    assert response.json()["completion_percentage"] == 0


def test_get_all_projects():
    reset_database()
    assert client.get("/projects").json() == []
    client.post("/projects", json=sample_project())
    client.post("/projects", json=sample_project(completion=80))
    response = client.get("/projects")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_project_by_id():
    reset_database()
    client.post("/projects", json=sample_project())
    response = client.get("/projects/1")
    assert response.status_code == 200
    assert response.json()["location"] == "Pune"


def test_get_project_invalid_id_returns_404():
    reset_database()
    response = client.get("/projects/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Project with ID 999 not found"


def test_update_project_some_fields():
    reset_database()
    client.post("/projects", json=sample_project())
    response = client.put("/projects/1", json={"completion_percentage": 65, "budget": 3000000})
    assert response.status_code == 200
    data = response.json()
    assert data["completion_percentage"] == 65
    assert data["budget"] == 3000000.0
    assert data["project_name"] == "City Mall"


def test_update_project_all_fields():
    reset_database()
    client.post("/projects", json=sample_project())
    new_values = {
        "project_name": "Metro Bridge",
        "location": "Mumbai",
        "project_manager": "Sneha Iyer",
        "budget": 9000000.5,
        "completion_percentage": 100,
    }
    response = client.put("/projects/1", json=new_values)
    assert response.status_code == 200
    data = response.json()
    assert data["project_name"] == "Metro Bridge"
    assert data["project_manager"] == "Sneha Iyer"
    assert data["completion_percentage"] == 100


def test_update_with_invalid_values_is_rejected():
    reset_database()
    client.post("/projects", json=sample_project())
    assert client.put("/projects/1", json={"budget": 0}).status_code == 422
    assert client.put("/projects/1", json={"completion_percentage": 150}).status_code == 422
    assert client.get("/projects/1").json()["budget"] == 2500000.0


def test_update_invalid_id_returns_404():
    reset_database()
    response = client.put("/projects/999", json={"completion_percentage": 10})
    assert response.status_code == 404


def test_delete_project():
    reset_database()
    client.post("/projects", json=sample_project())
    response = client.delete("/projects/1")
    assert response.status_code == 200
    assert client.get("/projects/1").status_code == 404


def test_delete_invalid_id_returns_404():
    reset_database()
    response = client.delete("/projects/999")
    assert response.status_code == 404


def test_budget_must_be_greater_than_zero():
    reset_database()
    assert client.post("/projects", json=sample_project(budget=0)).status_code == 422
    assert client.post("/projects", json=sample_project(budget=-100)).status_code == 422
    assert client.post("/projects", json=sample_project(budget=0.01)).status_code == 201


def test_completion_percentage_range():
    reset_database()
    assert client.post("/projects", json=sample_project(completion=0)).status_code == 201
    assert client.post("/projects", json=sample_project(completion=100)).status_code == 201
    assert client.post("/projects", json=sample_project(completion=-1)).status_code == 422
    assert client.post("/projects", json=sample_project(completion=101)).status_code == 422


def test_missing_or_blank_fields_are_rejected():
    reset_database()
    project = sample_project()
    del project["location"]
    assert client.post("/projects", json=project).status_code == 422
    project = sample_project()
    project["project_manager"] = "  "
    assert client.post("/projects", json=project).status_code == 422


def test_non_number_id_is_rejected():
    response = client.get("/projects/abc")
    assert response.status_code == 422


def test_get_projects_below_50():
    reset_database()
    client.post("/projects", json=sample_project(completion=10))
    client.post("/projects", json=sample_project(completion=49))
    client.post("/projects", json=sample_project(completion=50))
    client.post("/projects", json=sample_project(completion=90))
    response = client.get("/projects/below-50")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    for project in data:
        assert project["completion_percentage"] < 50
