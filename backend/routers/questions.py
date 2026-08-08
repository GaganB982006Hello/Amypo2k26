"""
Questions Router
POST /api/v1/questions — Create question
GET /api/v1/questions — List questions
GET /api/v1/questions/{id} — Get question
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid

from database import get_db
from models import Question, Rubric
from schemas import QuestionCreate, QuestionResponse

router = APIRouter()


@router.post("/questions", response_model=QuestionResponse, tags=["Questions"])
async def create_question(question_data: QuestionCreate, db: Session = Depends(get_db)):
    """Create a new question with reference answer."""
    # Validate rubric exists
    rubric = db.query(Rubric).filter(Rubric.id == question_data.rubric_id).first()
    if not rubric:
        raise HTTPException(status_code=404, detail="Rubric not found")

    question = Question(
        id=str(uuid.uuid4()),
        rubric_id=question_data.rubric_id,
        question_text=question_data.question_text,
        reference_answer=question_data.reference_answer,
        subject=question_data.subject,
        difficulty=question_data.difficulty
    )
    db.add(question)
    db.commit()
    db.refresh(question)
    return question


@router.get("/questions", response_model=List[QuestionResponse], tags=["Questions"])
async def list_questions(
    subject: Optional[str] = None,
    rubric_id: Optional[str] = None,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """List all questions, optionally filtered."""
    query = db.query(Question)
    if subject:
        query = query.filter(Question.subject.ilike(f"%{subject}%"))
    if rubric_id:
        query = query.filter(Question.rubric_id == rubric_id)
    return query.offset(skip).limit(limit).all()


@router.get("/questions/{question_id}", response_model=QuestionResponse, tags=["Questions"])
async def get_question(question_id: str, db: Session = Depends(get_db)):
    """Get a specific question by ID."""
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    return question


@router.delete("/questions/{question_id}", tags=["Questions"])
async def delete_question(question_id: str, db: Session = Depends(get_db)):
    """Delete a question."""
    question = db.query(Question).filter(Question.id == question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail="Question not found")
    db.delete(question)
    db.commit()
    return {"message": "Question deleted successfully"}
