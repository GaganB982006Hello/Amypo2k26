"""
Rubrics Router
POST /api/v1/rubrics — Create rubric
GET /api/v1/rubrics — List rubrics
GET /api/v1/rubrics/{id} — Get rubric
"""
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List
import uuid

from database import get_db
from models import Rubric
from schemas import RubricCreate, RubricResponse

router = APIRouter()


@router.post("/rubrics", response_model=RubricResponse, tags=["Rubrics"])
async def create_rubric(rubric_data: RubricCreate, db: Session = Depends(get_db)):
    """Create a new grading rubric."""
    total_max = sum(c.max_score for c in rubric_data.criteria)
    rubric = Rubric(
        id=str(uuid.uuid4()),
        name=rubric_data.name,
        subject=rubric_data.subject,
        description=rubric_data.description,
        criteria=[c.model_dump() for c in rubric_data.criteria],
        total_max_score=total_max
    )
    db.add(rubric)
    db.commit()
    db.refresh(rubric)
    return rubric


@router.get("/rubrics", response_model=List[RubricResponse], tags=["Rubrics"])
async def list_rubrics(
    subject: str = None,
    skip: int = 0,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """List all rubrics, optionally filtered by subject."""
    query = db.query(Rubric)
    if subject:
        query = query.filter(Rubric.subject.ilike(f"%{subject}%"))
    return query.offset(skip).limit(limit).all()


@router.get("/rubrics/{rubric_id}", response_model=RubricResponse, tags=["Rubrics"])
async def get_rubric(rubric_id: str, db: Session = Depends(get_db)):
    """Get a specific rubric by ID."""
    rubric = db.query(Rubric).filter(Rubric.id == rubric_id).first()
    if not rubric:
        raise HTTPException(status_code=404, detail="Rubric not found")
    return rubric


@router.delete("/rubrics/{rubric_id}", tags=["Rubrics"])
async def delete_rubric(rubric_id: str, db: Session = Depends(get_db)):
    """Delete a rubric."""
    rubric = db.query(Rubric).filter(Rubric.id == rubric_id).first()
    if not rubric:
        raise HTTPException(status_code=404, detail="Rubric not found")
    db.delete(rubric)
    db.commit()
    return {"message": "Rubric deleted successfully"}
