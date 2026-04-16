def test_get_workouts_and_exercises(client):
    workouts_resp = client.get("/workouts")
    exercises_resp = client.get("/exercises")

    assert workouts_resp.status_code == 200
    assert isinstance(workouts_resp.json, list)
    assert exercises_resp.status_code == 200
    assert isinstance(exercises_resp.json, list)


def test_create_exercise_validation(client):
    response = client.post(
        "/exercises",
        json={"name": "", "category": "Strength", "equipment_needed": True},
    )

    assert response.status_code == 400
    assert "name" in response.json["errors"]


def test_add_workout_exercise_allows_zero_values(client):
    response = client.post(
        "/workouts/1/exercises/2/workout_exercises",
        json={"reps": 0},
    )

    assert response.status_code == 201
    assert response.json["reps"] == 0
