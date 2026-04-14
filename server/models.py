from datetime import date
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint, UniqueConstraint
from sqlalchemy.orm import validates

from flask import abort

db = SQLAlchemy()

class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    category = db.Column(db.String(120), nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan",
        overlaps="exercises,workouts",
    )
    workouts = db.relationship(
        "Workout",
        secondary="workout_exercises",
        back_populates="exercises",
        overlaps="workout_exercises",
    )

    __table_args__ = (
        CheckConstraint("trim(name) != ''", name="ck_exercise_name_not_empty"),
        CheckConstraint("trim(category) != ''", name="ck_exercise_category_not_empty"),
    )

    @validates("name", "category")
    def validate_non_empty_string(self, key, value):
        if not value or not isinstance(value, str) or not value.strip():
            raise AssertionError(f"{key} must be a non-empty string.")
        return value.strip()

    @validates("equipment_needed")
    def validate_equipment_needed(self, key, value):
        if not isinstance(value, bool):
            raise AssertionError("equipment_needed must be a boolean.")
        return value

class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan",
        overlaps="exercises,workouts",
    )
    exercises = db.relationship(
        "Exercise",
        secondary="workout_exercises",
        back_populates="workouts",
        overlaps="workout_exercises",
    )

    __table_args__ = (
        CheckConstraint("duration_minutes >= 0", name="ck_workout_duration_non_negative"),
    )

    @validates("date")
    def validate_date(self, key, value):
        if not isinstance(value, date):
            raise AssertionError("date must be a valid date.")
        return value

    @validates("duration_minutes")
    def validate_duration(self, key, value):
        if not isinstance(value, int) or value < 0:
            raise AssertionError("duration_minutes must be a non-negative integer.")
        return value

class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    workout = db.relationship(
        "Workout",
        back_populates="workout_exercises",
        overlaps="exercises,workouts",
    )
    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises",
        overlaps="exercises,workouts",
    )

    __table_args__ = (
        UniqueConstraint("workout_id", "exercise_id", name="uq_workout_exercise"),
        CheckConstraint("reps >= 0", name="ck_workout_exercise_reps_non_negative"),
        CheckConstraint("sets >= 0", name="ck_workout_exercise_sets_non_negative"),
        CheckConstraint("duration_seconds >= 0", name="ck_workout_exercise_duration_non_negative"),
    )

    @validates("reps", "sets", "duration_seconds")
    def validate_numeric_fields(self, key, value):
        if value is None:
            return None
        if not isinstance(value, int) or value < 0:
            raise AssertionError(f"{key} must be a non-negative integer.")
        return value
