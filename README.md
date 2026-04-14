# Workout Tracker Backend API

A Flask backend API for a workout tracking application. This project uses Flask, SQLAlchemy, Flask-Migrate, and Marshmallow to manage workouts, exercises, and workout exercise associations.

## Installation

1. Install dependencies:
   ```bash
   pipenv install
   ```
2. Create the database and run migrations:
   ```bash
   export FLASK_APP=server.app
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```
3. Seed the database:
   ```bash
   pipenv run python seed.py
   ```

## Run

Start the development server:

```bash
export FLASK_APP=server.app
flask run --port 5555
```

## API Endpoints

- `GET /workouts` - List all workouts
- `GET /workouts/<id>` - Get a single workout with associated exercises
- `POST /workouts` - Create a new workout
- `DELETE /workouts/<id>` - Delete a workout
- `GET /exercises` - List all exercises
- `GET /exercises/<id>` - Get a single exercise and associated workouts
- `POST /exercises` - Create a new exercise
- `DELETE /exercises/<id>` - Delete an exercise
- `POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` - Add an exercise to a workout

## Notes

- The seed script clears and recreates the database schema, then inserts sample workouts, exercises, and workout exercise associations.
- Validation is applied at the database, model, and schema levels.
