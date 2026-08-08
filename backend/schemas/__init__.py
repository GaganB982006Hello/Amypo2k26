"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional, List, Any
from datetime import datetime


# ─── Rubric Schemas ──────────────────────────────────────────────────────────

class RubricCriterion(BaseModel):
    name: str
    description: str
    max_score: float
    keywords: List[str] = []
    weight: float = 1.0


class RubricCreate(BaseModel):
    name: str
    subject: str
    description: Optional[str] = None
    criteria: List[RubricCriterion]


class RubricResponse(BaseModel):
    id: str
    name: str
    subject: str
    description: Optional[str]
    criteria: List[Any]
    total_max_score: float
    created_at: datetime

    class Config:
        from_attributes = True


# ─── Question Schemas ─────────────────────────────────────────────────────────

class QuestionCreate(BaseModel):
    rubric_id: str
    question_text: str
    reference_answer: str
    subject: str
    difficulty: str = "medium"


class QuestionResponse(BaseModel):
    id: str
    rubric_id: str
    question_text: str
    reference_answer: str
    subject: str
    difficulty: str
    created_at: datetime

    class Config:
        from_attributes = True


# ─── Evaluate Schemas (Official API Contract) ─────────────────────────────────

class EvaluateRequest(BaseModel):
    submission_id: Optional[str] = None
    question_id: str
    answer_text: str
    rubric_id: str
    student_id: Optional[str] = None
    student_name: Optional[str] = None


class CriterionResult(BaseModel):
    criterion_name: str
    score: float
    max_score: float
    semantic_score: float
    keyword_coverage: float
    feedback: str
    missed_keywords: List[str] = []


class EvaluateResponse(BaseModel):
    submission_id: str
    score: float
    max_score: float
    percentage: float
    grade: str
    feedback: str
    duplicate_flag: bool
    duplicate_similarity: float
    duplicate_of: Optional[str] = None
    criteria_breakdown: List[CriterionResult]


# ─── Submission Schemas ───────────────────────────────────────────────────────

class SubmissionResponse(BaseModel):
    id: str
    question_id: str
    rubric_id: str
    student_id: Optional[str]
    student_name: Optional[str]
    answer_text: str
    ai_score: Optional[float]
    instructor_score: Optional[float]
    final_score: Optional[float]
    max_score: Optional[float]
    feedback: Optional[str]
    criteria_breakdown: Optional[List[Any]]
    duplicate_flag: bool
    duplicate_similarity: float
    duplicate_of: Optional[str]
    instructor_note: Optional[str]
    is_approved: bool
    status: str
    submitted_at: datetime
    evaluated_at: Optional[datetime]

    class Config:
        from_attributes = True


class OverrideRequest(BaseModel):
    submission_id: str
    instructor_score: float
    instructor_note: str
    override_by: Optional[str] = "instructor"


# ─── Health Schema ────────────────────────────────────────────────────────────

class HealthResponse(BaseModel):
    status: str
    model_loaded: bool
    version: str
    uptime_seconds: float
