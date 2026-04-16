from marshmallow import Schema, fields, validates, ValidationError, validates_schema
from marshmallow.validate import Length, Range

class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=Length(min=1))
    category = fields.Str(required=True, validate=Length(min=1))
    equipment_needed = fields.Bool(required=True)
    workouts = fields.Method("get_workout_summaries", dump_only=True)

    def get_workout_summaries(self, obj):
        return [
            {
                "id": workout.id,
                "date": workout.date.isoformat(),
                "duration_minutes": workout.duration_minutes,
                "notes": workout.notes,
            }
            for workout in getattr(obj, "workouts", [])
        ]

    @validates("name")
    def validate_name(self, value):
        if not value.strip():
            raise ValidationError("name cannot be blank.")

    @validates("category")
    def validate_category(self, value):
        if not value.strip():
            raise ValidationError("category cannot be blank.")

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(required=True)
    exercise_id = fields.Int(required=True)
    reps = fields.Int(validate=Range(min=0))
    sets = fields.Int(validate=Range(min=0))
    duration_seconds = fields.Int(validate=Range(min=0))
    exercise = fields.Nested(ExerciseSchema, dump_only=True)

class WorkoutExerciseCreateSchema(Schema):
    reps = fields.Int(validate=Range(min=0))
    sets = fields.Int(validate=Range(min=0))
    duration_seconds = fields.Int(validate=Range(min=0))

    @validates_schema
    def validate_workout_exercise(self, data, **kwargs):
        if (
            data.get("reps") is None
            and data.get("sets") is None
            and data.get("duration_seconds") is None
        ):
            raise ValidationError(
                "At least one of reps, sets, or duration_seconds must be provided."
            )

class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True, validate=Range(min=0))
    notes = fields.Str(allow_none=True)
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema), dump_only=True)
    exercises = fields.Method("get_exercise_summaries", dump_only=True)

    def get_exercise_summaries(self, obj):
        return [
            {
                "exercise_id": item.exercise.id,
                "name": item.exercise.name,
                "category": item.exercise.category,
                "equipment_needed": item.exercise.equipment_needed,
                "reps": item.reps,
                "sets": item.sets,
                "duration_seconds": item.duration_seconds,
            }
            for item in getattr(obj, "workout_exercises", [])
        ]

    @validates("date")
    def validate_date(self, value):
        if value is None:
            raise ValidationError("date is required.")
