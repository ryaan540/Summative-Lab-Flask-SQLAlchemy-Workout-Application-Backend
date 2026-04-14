#!/usr/bin/env python3
from datetime import date

from server.app import app
from server.models import db, Exercise, Workout, WorkoutExercise

with app.app_context():
    db.drop_all()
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

    workout_exercises = [
        WorkoutExercise(
            workout=workouts[0],
            exercise=exercises[0],
            reps=12,
            sets=4,
        ),
        WorkoutExercise(
            workout=workouts[1],
            exercise=exercises[1],
            reps=15,
            sets=3,
        ),
        WorkoutExercise(
            workout=workouts[1],
            exercise=exercises[2],
            duration_seconds=60,
        ),
    ]

    db.session.add_all(workout_exercises)
    db.session.commit()
    print("Database seeded successfully.")
