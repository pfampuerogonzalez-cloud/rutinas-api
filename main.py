from pathlib import Path

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.security import OAuth2PasswordRequestForm

from database import get_connection
from auth import hash_password, verify_password, create_access_token, get_current_user
from models import (
    UserCreate,
    UserResponse,
    Token,
    MuscleGroupResponse,
    GoalResponse,
    ExerciseResponse,
    ExerciseCreate,
    RoutineResponse,
    RoutineCreate,
    RoutineDetailResponse,
    RoutineExerciseResponse,
    RoutineExerciseCreate,
)

app = FastAPI(title="Rutinas API", description="API para crear rutinas de entrenamiento por grupos musculares y objetivos", version="1.0.0")

FRONTEND_DIR = Path(__file__).parent / "frontend"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -- Auth --

@app.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def register(body: UserCreate):
    conn = get_connection()
    existing = conn.execute("SELECT id FROM users WHERE username = ?", (body.username,)).fetchone()
    if existing:
        conn.close()
        raise HTTPException(status_code=400, detail="El usuario ya existe")

    hashed = hash_password(body.password)
    cur = conn.execute("INSERT INTO users (username, hashed_password) VALUES (?, ?)", (body.username, hashed))
    conn.commit()
    user_id = cur.lastrowid
    conn.close()
    return {"id": user_id, "username": body.username}


@app.post("/token", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    conn = get_connection()
    user = conn.execute("SELECT * FROM users WHERE username = ?", (form_data.username,)).fetchone()
    conn.close()

    if not user or not verify_password(form_data.password, user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Usuario o contraseña incorrectos")

    token = create_access_token({"sub": user["username"]})
    return {"access_token": token, "token_type": "bearer"}


# -- Muscle Groups --

@app.get("/muscle-groups", response_model=list[MuscleGroupResponse])
def list_muscle_groups(_=Depends(get_current_user)):
    conn = get_connection()
    rows = conn.execute("SELECT * FROM muscle_groups ORDER BY id").fetchall()
    conn.close()
    return [dict(r) for r in rows]


# -- Goals --

@app.get("/goals", response_model=list[GoalResponse])
def list_goals(_=Depends(get_current_user)):
    conn = get_connection()
    rows = conn.execute("SELECT * FROM goals ORDER BY id").fetchall()
    conn.close()
    return [dict(r) for r in rows]


# -- Exercises --

@app.get("/exercises", response_model=list[ExerciseResponse])
def list_exercises(muscle_group_id: int = None, _=Depends(get_current_user)):
    conn = get_connection()
    if muscle_group_id:
        rows = conn.execute("SELECT * FROM exercises WHERE muscle_group_id = ? ORDER BY id", (muscle_group_id,)).fetchall()
    else:
        rows = conn.execute("SELECT * FROM exercises ORDER BY id").fetchall()
    conn.close()
    return [dict(r) for r in rows]


@app.get("/exercises/{exercise_id}", response_model=ExerciseResponse)
def get_exercise(exercise_id: int, _=Depends(get_current_user)):
    conn = get_connection()
    row = conn.execute("SELECT * FROM exercises WHERE id = ?", (exercise_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado")
    return dict(row)


@app.post("/exercises", response_model=ExerciseResponse, status_code=status.HTTP_201_CREATED)
def create_exercise(body: ExerciseCreate, _=Depends(get_current_user)):
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO exercises (name, description, muscle_group_id, difficulty, equipment, instructions) VALUES (?, ?, ?, ?, ?, ?)",
        (body.name, body.description, body.muscle_group_id, body.difficulty, body.equipment, body.instructions),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM exercises WHERE id = ?", (cur.lastrowid,)).fetchone()
    conn.close()
    return dict(row)


# -- Routines --

@app.get("/routines", response_model=list[RoutineResponse])
def list_routines(goal_id: int = None, _=Depends(get_current_user)):
    conn = get_connection()
    if goal_id:
        rows = conn.execute("SELECT * FROM routines WHERE goal_id = ? ORDER BY id", (goal_id,)).fetchall()
    else:
        rows = conn.execute("SELECT * FROM routines ORDER BY id").fetchall()
    conn.close()
    return [dict(r) for r in rows]


@app.get("/routines/{routine_id}", response_model=RoutineDetailResponse)
def get_routine(routine_id: int, _=Depends(get_current_user)):
    conn = get_connection()

    routine = conn.execute("SELECT * FROM routines WHERE id = ?", (routine_id,)).fetchone()
    if not routine:
        conn.close()
        raise HTTPException(status_code=404, detail="Rutina no encontrada")

    ex_rows = conn.execute(
        """SELECT re.*, e.id as e_id, e.name, e.description, e.muscle_group_id,
                  e.difficulty, e.equipment, e.instructions
           FROM routine_exercises re
           JOIN exercises e ON e.id = re.exercise_id
           WHERE re.routine_id = ?
           ORDER BY re.day, re.sort_order""",
        (routine_id,),
    ).fetchall()
    conn.close()

    exercises = []
    for r in ex_rows:
        exercises.append({
            "id": r["id"],
            "exercise_id": r["exercise_id"],
            "day": r["day"],
            "sets": r["sets"],
            "reps": r["reps"],
            "rest_seconds": r["rest_seconds"],
            "sort_order": r["sort_order"],
            "exercise": {
                "id": r["e_id"],
                "name": r["name"],
                "description": r["description"],
                "muscle_group_id": r["muscle_group_id"],
                "difficulty": r["difficulty"],
                "equipment": r["equipment"],
                "instructions": r["instructions"],
            },
        })

    result = dict(routine)
    result["exercises"] = exercises
    return result


@app.post("/routines", response_model=RoutineResponse, status_code=status.HTTP_201_CREATED)
def create_routine(body: RoutineCreate, user: dict = Depends(get_current_user)):
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO routines (name, description, goal_id, difficulty, duration_weeks, created_by) VALUES (?, ?, ?, ?, ?, ?)",
        (body.name, body.description, body.goal_id, body.difficulty, body.duration_weeks, user["id"]),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM routines WHERE id = ?", (cur.lastrowid,)).fetchone()
    conn.close()
    return dict(row)


@app.post("/routines/{routine_id}/exercises", response_model=RoutineExerciseResponse, status_code=status.HTTP_201_CREATED)
def add_exercise_to_routine(routine_id: int, body: RoutineExerciseCreate, _=Depends(get_current_user)):
    conn = get_connection()

    routine = conn.execute("SELECT id FROM routines WHERE id = ?", (routine_id,)).fetchone()
    if not routine:
        conn.close()
        raise HTTPException(status_code=404, detail="Rutina no encontrada")

    exercise = conn.execute("SELECT id FROM exercises WHERE id = ?", (body.exercise_id,)).fetchone()
    if not exercise:
        conn.close()
        raise HTTPException(status_code=404, detail="Ejercicio no encontrado")

    cur = conn.execute(
        "INSERT INTO routine_exercises (routine_id, exercise_id, day, sets, reps, rest_seconds, sort_order) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (routine_id, body.exercise_id, body.day, body.sets, body.reps, body.rest_seconds, body.sort_order),
    )
    conn.commit()
    row = conn.execute("SELECT * FROM routine_exercises WHERE id = ?", (cur.lastrowid,)).fetchone()
    conn.close()
    return dict(row)


# -- Startup --

@app.on_event("startup")
def startup():
    from seed import seed
    seed()


# -- Frontend (catch-all para servir HTML/CSS/JS) --

from fastapi import Request
from fastapi.responses import FileResponse, JSONResponse


@app.api_route("/{path:path}", methods=["GET"])
def serve_frontend(path: str):
    if not FRONTEND_DIR.exists():
        return JSONResponse({"detail": "Frontend no encontrado"}, status_code=404)

    file = FRONTEND_DIR / path
    if file.is_file():
        return FileResponse(str(file))

    file = FRONTEND_DIR / f"{path}.html"
    if file.is_file():
        return FileResponse(str(file))

    index = FRONTEND_DIR / "index.html"
    if index.is_file():
        return FileResponse(str(index))

    return JSONResponse({"detail": "Not Found"}, status_code=404)
