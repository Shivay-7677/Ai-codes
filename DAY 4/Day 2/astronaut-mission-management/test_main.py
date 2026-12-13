from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from database import Base, get_db
from main import app

test_engine = create_engine("sqlite:///./test_space_missions.db", connect_args={"check_same_thread": False})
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


def sample_mission(duration=180, status="Planned"):
    return {
        "astronaut_name": "Kalpana Singh",
        "mission_name": "Artemis Support",
        "destination": "Moon",
        "mission_duration": duration,
        "mission_status": status,
    }


def test_home():
    response = client.get("/")
    assert response.status_code == 200


def test_create_mission():
    reset_database()
    response = client.post("/missions", json=sample_mission())
    assert response.status_code == 201
    data = response.json()
    assert data["mission_id"] == 1
    assert data["destination"] == "Moon"
    assert data["mission_status"] == "Planned"


def test_status_defaults_to_planned():
    reset_database()
    mission = sample_mission()
    del mission["mission_status"]
    response = client.post("/missions", json=mission)
    assert response.status_code == 201
    assert response.json()["mission_status"] == "Planned"


def test_get_all_missions():
    reset_database()
    assert client.get("/missions").json() == []
    client.post("/missions", json=sample_mission())
    client.post("/missions", json=sample_mission(status="Active"))
    response = client.get("/missions")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_get_mission_by_id():
    reset_database()
    client.post("/missions", json=sample_mission())
    response = client.get("/missions/1")
    assert response.status_code == 200
    assert response.json()["astronaut_name"] == "Kalpana Singh"


def test_get_mission_invalid_id_returns_404():
    reset_database()
    response = client.get("/missions/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Mission with ID 999 not found"


def test_update_mission_some_fields():
    reset_database()
    client.post("/missions", json=sample_mission())
    response = client.put("/missions/1", json={"mission_status": "Active", "destination": "Mars"})
    assert response.status_code == 200
    data = response.json()
    assert data["mission_status"] == "Active"
    assert data["destination"] == "Mars"
    assert data["mission_duration"] == 180


def test_update_with_invalid_values_is_rejected():
    reset_database()
    client.post("/missions", json=sample_mission())
    assert client.put("/missions/1", json={"mission_status": "Cancelled"}).status_code == 422
    assert client.put("/missions/1", json={"mission_duration": 0}).status_code == 422
    assert client.get("/missions/1").json()["mission_status"] == "Planned"


def test_update_invalid_id_returns_404():
    reset_database()
    response = client.put("/missions/999", json={"mission_status": "Active"})
    assert response.status_code == 404


def test_delete_mission():
    reset_database()
    client.post("/missions", json=sample_mission())
    response = client.delete("/missions/1")
    assert response.status_code == 200
    assert client.get("/missions/1").status_code == 404


def test_delete_invalid_id_returns_404():
    reset_database()
    response = client.delete("/missions/999")
    assert response.status_code == 404


def test_duration_must_be_greater_than_zero():
    reset_database()
    assert client.post("/missions", json=sample_mission(duration=0)).status_code == 422
    assert client.post("/missions", json=sample_mission(duration=-10)).status_code == 422
    assert client.post("/missions", json=sample_mission(duration=1)).status_code == 201


def test_invalid_status_on_create_is_rejected():
    reset_database()
    assert client.post("/missions", json=sample_mission(status="active")).status_code == 422
    assert client.post("/missions", json=sample_mission(status="Cancelled")).status_code == 422


def test_all_valid_statuses_are_accepted():
    reset_database()
    for status in ["Planned", "Active", "Completed"]:
        assert client.post("/missions", json=sample_mission(status=status)).status_code == 201


def test_missing_or_blank_fields_are_rejected():
    reset_database()
    mission = sample_mission()
    del mission["mission_name"]
    assert client.post("/missions", json=mission).status_code == 422
    mission = sample_mission()
    mission["astronaut_name"] = ""
    assert client.post("/missions", json=mission).status_code == 422


def test_non_number_id_is_rejected():
    response = client.get("/missions/abc")
    assert response.status_code == 422


def test_get_active_missions():
    reset_database()
    client.post("/missions", json=sample_mission(status="Planned"))
    client.post("/missions", json=sample_mission(status="Active"))
    client.post("/missions", json=sample_mission(status="Completed"))
    client.post("/missions", json=sample_mission(status="Active"))
    response = client.get("/missions/active")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    for mission in data:
        assert mission["mission_status"] == "Active"
