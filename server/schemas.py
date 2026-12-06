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