from marshmallow import Schema, ValidationError, fields, validate, validates_schema


def not_blank(value):
    if not isinstance(value, str) or not value.strip():
        raise ValidationError("Field cannot be blank.")


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(
        required=True,
        validate=[validate.Length(min=1, max=100), not_blank],
    )
    category = fields.Str(
        required=True,
        validate=[validate.Length(min=1, max=50), not_blank],
    )
    equipment_needed = fields.Bool(load_default=False)


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(dump_only=True)
    reps = fields.Int(
        strict=True,
        allow_none=True,
        load_default=None,
        validate=validate.Range(min=1, max=10_000),
    )
    sets = fields.Int(
        strict=True,
        allow_none=True,
        load_default=None,
        validate=validate.Range(min=1, max=1_000),
    )
    duration_seconds = fields.Int(
        strict=True,
        allow_none=True,
        load_default=None,
        validate=validate.Range(min=1, max=24 * 60 * 60),
    )