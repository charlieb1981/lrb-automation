import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models import Base, Activity, Order, Response
from src.validator import get_all_flaws
from src.actions import add_activity, add_order
import src.database
import src.actions
import src.validator

@pytest.fixture
def temp_db(monkeypatch):
    # Use in-memory SQLite for tests
    engine = create_engine("sqlite://")
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

    def mock_get_session(engine_override=None):
        return SessionLocal()

    # Patch get_session in all modules that use it
    monkeypatch.setattr(src.database, "get_session", mock_get_session)
    monkeypatch.setattr(src.actions, "get_session", mock_get_session)
    monkeypatch.setattr(src.validator, "get_session", mock_get_session)

    return engine

def test_get_all_flaws_safe(temp_db):
    # Add one flawed activity
    add_activity(project="", description="Bad activity", hours=0, status="completed")

    # Add one valid activity
    add_activity(project="Good Project", description="Good activity", hours=5, status="completed")

    # Add one flawed order
    add_order(item="Wire", supplier="", price=100, quantity=0, status="ordered", project="Project A")

    flaws = get_all_flaws()

    assert len(flaws['activities']) == 1
    assert "Missing project name." in flaws['activities'][0]['flaws']

    assert len(flaws['orders']) == 1
    assert "Missing supplier." in flaws['orders'][0]['flaws']

    # Verify no file was created
    import os
    assert not os.path.exists("contractor_assist.db")
