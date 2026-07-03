from pydantic import BaseModel
from typing import Optional


class UserCreate(BaseModel):
    username: str
    password: str


class UserResponse(BaseModel):
    id: int
    username: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    username: Optional[str] = None


class MuscleGroupResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None


class GoalResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None


class ExerciseResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    muscle_group_id: int
    difficulty: Optional[str] = None
    equipment: Optional[str] = None
    instructions: Optional[str] = None


class ExerciseCreate(BaseModel):
    name: str
    description: Optional[str] = None
    muscle_group_id: int
    difficulty: Optional[str] = "intermedio"
    equipment: Optional[str] = None
    instructions: Optional[str] = None


class RoutineResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    goal_id: int
    difficulty: Optional[str] = None
    duration_weeks: Optional[int] = None
    created_at: Optional[str] = None
    created_by: Optional[int] = None


class RoutineCreate(BaseModel):
    name: str
    description: Optional[str] = None
    goal_id: int
    difficulty: Optional[str] = "intermedio"
    duration_weeks: Optional[int] = 4


class RoutineExerciseResponse(BaseModel):
    id: int
    exercise_id: int
    day: int
    sets: int
    reps: str
    rest_seconds: int
    sort_order: int
    exercise: Optional[ExerciseResponse] = None


class RoutineDetailResponse(RoutineResponse):
    exercises: list[RoutineExerciseResponse] = []


class RoutineExerciseCreate(BaseModel):
    exercise_id: int
    day: int
    sets: Optional[int] = 3
    reps: Optional[str] = "12"
    rest_seconds: Optional[int] = 60
    sort_order: Optional[int] = 0
