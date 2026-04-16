import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from server.app import app
from server.models import db, Exercise, Workout
from datetime import date


@pytest.fixture(scope="session")
def flask_app():
    app.config["TESTING"] = True
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    with app.app_context():
        db.create_all()
        exercises = [
            Exercise(name="Squat", category="Strength", equipment_needed=True),
            Exercise(name="Push-up", category="Strength", equipment_needed=False),
            Exercise(name="Plank", category="Core", equipment_needed=False),
        ]
        workouts = [
            Workout(date=date(2026, 4, 1), duration_minutes=45, notes="Leg day focus."),
            Workout(date=date(2026, 4, 3), duration_minutes=30, notes="Upper body and core."),
        ]
        db.session.add_all(exercises + workouts)
        db.session.commit()
        yield app
        db.session.remove()
        db.drop_all()


@pytest.fixture
def client(flask_app):
    return flask_app.test_client()
