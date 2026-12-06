# Workout Tracker API

## Description

A backend API for a workout tracking app used by personal trainers. It tracks workouts and the exercises in them. Exercises are reusable, so the same exercise can be added to many workouts, with sets, reps or duration for each one.

Built with Flask, SQLAlchemy and Marshmallow.

## Installation

1. Clone the repository and go into the folder:

```bash
git clone git@github.com:wairimumonicah461-blip/flask-workout-api.git
cd flask-workout-api
```

2. Install the dependencies and start the virtual environment:

```bash
pipenv install
pipenv shell
```

3. Go into the server folder and create the database:

```bash
cd server
export FLASK_APP=app.py
flask db upgrade
```

4. Add the example data:

```bash
python seed.py
```

## Running the app

```bash
python app.py
```

The API runs at http://127.0.0.1:5555.

## Endpoints

### Workouts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workouts` | List all workouts |
| GET | `/workouts/<id>` | Show one workout with its exercises, including reps, sets and duration |
| POST | `/workouts` | Create a workout |
| DELETE | `/workouts/<id>` | Delete a workout and its workout exercises |

### Exercises

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/exercises` | List all exercises |
| GET | `/exercises/<id>` | Show one exercise and the workouts it is in |
| POST | `/exercises` | Create an exercise |
| DELETE | `/exercises/<id>` | Delete an exercise and its workout exercises |

### Adding an exercise to a workout

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout, with reps, sets or duration |

## Example requests

Create a workout:

```json
{"date": "2026-12-06", "duration_minutes": 40, "notes": "Leg day"}
```

Create an exercise:

```json
{"name": "Lunges", "category": "Strength", "equipment_needed": false}
```

Add an exercise to a workout (at least one of `reps` or `duration_seconds` is required):

```json
{"reps": 12, "sets": 3}
```

## Validations

- **Table constraints:** unique exercise names, positive duration, reps, sets and seconds, and every workout exercise needs reps or duration.
- **Model validations:** blank exercise names are rejected, and duration, reps, sets and seconds must be positive.
- **Schema validations:** required fields, length and range limits, and the reps-or-duration rule.

## Notes

The versions in the `Pipfile` are newer than the ones in the lab instructions, because they were needed to run on Python 3.14.