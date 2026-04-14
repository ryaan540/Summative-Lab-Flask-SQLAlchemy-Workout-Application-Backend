from flask import Flask, jsonify, request, make_response
from flask_migrate import Migrate
from marshmallow import ValidationError

from server.models import db, Exercise, Workout, WorkoutExercise
from server.schemas import (
    ExerciseSchema,
    WorkoutSchema,
    WorkoutExerciseCreateSchema,
    WorkoutExerciseSchema,
)

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

migrate = Migrate(app, db)

db.init_app(app)

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)
workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)
workout_exercise_schema = WorkoutExerciseSchema()
workout_exercise_create_schema = WorkoutExerciseCreateSchema()

@app.route("/workouts", methods=["GET"])
def get_workouts():
    workouts = Workout.query.order_by(Workout.date.desc()).all()
    return jsonify(workouts_schema.dump(workouts)), 200

@app.route("/workouts/<int:id>", methods=["GET"])
def get_workout(id):
    workout = Workout.query.get_or_404(id)
    return jsonify(workout_schema.dump(workout)), 200

@app.route("/workouts", methods=["POST"])
def create_workout():
    data = request.get_json() or {}
    try:
        validated = workout_schema.load(data)
    except ValidationError as err:
        return make_response(jsonify({"errors": err.messages}), 400)

    workout = Workout(
        date=validated["date"],
        duration_minutes=validated["duration_minutes"],
        notes=validated.get("notes"),
    )
    db.session.add(workout)
    db.session.commit()
    return jsonify(workout_schema.dump(workout)), 201

@app.route("/workouts/<int:id>", methods=["DELETE"])
def delete_workout(id):
    workout = Workout.query.get_or_404(id)
    db.session.delete(workout)
    db.session.commit()
    return jsonify({"message": "Workout deleted."}), 200

@app.route("/exercises", methods=["GET"])
def get_exercises():
    exercises = Exercise.query.order_by(Exercise.name).all()
    return jsonify(exercises_schema.dump(exercises)), 200

@app.route("/exercises/<int:id>", methods=["GET"])
def get_exercise(id):
    exercise = Exercise.query.get_or_404(id)
    return jsonify(exercise_schema.dump(exercise)), 200

@app.route("/exercises", methods=["POST"])
def create_exercise():
    data = request.get_json() or {}
    try:
        validated = exercise_schema.load(data)
    except ValidationError as err:
        return make_response(jsonify({"errors": err.messages}), 400)

    exercise = Exercise(
        name=validated["name"],
        category=validated["category"],
        equipment_needed=validated["equipment_needed"],
    )
    db.session.add(exercise)
    db.session.commit()
    return jsonify(exercise_schema.dump(exercise)), 201

@app.route("/exercises/<int:id>", methods=["DELETE"])
def delete_exercise(id):
    exercise = Exercise.query.get_or_404(id)
    db.session.delete(exercise)
    db.session.commit()
    return jsonify({"message": "Exercise deleted."}), 200

@app.route("/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises", methods=["POST"])
def add_exercise_to_workout(workout_id, exercise_id):
    workout = Workout.query.get_or_404(workout_id)
    exercise = Exercise.query.get_or_404(exercise_id)
    data = request.get_json() or {}
    try:
        validated = workout_exercise_create_schema.load(data)
    except ValidationError as err:
        return make_response(jsonify({"errors": err.messages}), 400)

    existing = WorkoutExercise.query.filter_by(
        workout_id=workout.id,
        exercise_id=exercise.id,
    ).first()
    if existing:
        return make_response(
            jsonify({"errors": ["This exercise is already added to the workout."]}), 400
        )

    workout_exercise = WorkoutExercise(
        workout=workout,
        exercise=exercise,
        reps=validated.get("reps"),
        sets=validated.get("sets"),
        duration_seconds=validated.get("duration_seconds"),
    )
    db.session.add(workout_exercise)
    db.session.commit()
    return jsonify(workout_exercise_schema.dump(workout_exercise)), 201

if __name__ == "__main__":
    app.run(port=5555, debug=True)
