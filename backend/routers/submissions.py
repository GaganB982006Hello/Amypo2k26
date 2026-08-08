"""
Submissions Router
GET /api/v1/submissions — List submissions
GET /api/v1/submissions/{id} — Get submission
POST /api/v1/override — Instructor override
POST /api/v1/ingest — Upload file submission
"""
from datetime import datetime
from fastapi import APIRouter, HTTPException, Depends, UploadFile, File, Form
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid

from database import get_db
from models import Submission, Question, Rubric
from schemas import SubmissionResponse, OverrideRequest
from services.ingestion import ingest_file
from routers.evaluate import evaluate_submission
from schemas import EvaluateRequest

router = APIRouter()


@router.get("/submissions", response_model=List[SubmissionResponse], tags=["Submissions"])
async def list_submissions(
    question_id: Optional[str] = None,
    duplicate_only: Optional[bool] = None,
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """List all submissions with optional filters."""
    query = db.query(Submission)
    if question_id:
        query = query.filter(Submission.question_id == question_id)
    if duplicate_only is not None:
        query = query.filter(Submission.duplicate_flag == duplicate_only)
    if status:
        query = query.filter(Submission.status == status)
    submissions = query.order_by(Submission.submitted_at.desc()).offset(skip).limit(limit).all()

    results = []
    for s in submissions:
        results.append(SubmissionResponse(
            id=s.id,
            question_id=s.question_id,
            rubric_id=s.rubric_id,
            student_id=s.student_id,
            student_name=s.student_name,
            answer_text=s.answer_text,
            ai_score=s.ai_score,
            instructor_score=s.instructor_score,
            final_score=s.final_score,
            max_score=s.max_score,
            feedback=s.feedback,
            criteria_breakdown=s.criteria_breakdown,
            duplicate_flag=s.duplicate_flag,
            duplicate_similarity=s.duplicate_similarity,
            duplicate_of=s.duplicate_of,
            instructor_note=s.instructor_note,
            is_approved=s.is_approved,
            status=s.status,
            submitted_at=s.submitted_at,
            evaluated_at=s.evaluated_at
        ))
    return results


@router.get("/submissions/{submission_id}", response_model=SubmissionResponse, tags=["Submissions"])
async def get_submission(submission_id: str, db: Session = Depends(get_db)):
    """Get a specific submission by ID."""
    s = db.query(Submission).filter(Submission.id == submission_id).first()
    if not s:
        raise HTTPException(status_code=404, detail="Submission not found")
    return SubmissionResponse(
        id=s.id,
        question_id=s.question_id,
        rubric_id=s.rubric_id,
        student_id=s.student_id,
        student_name=s.student_name,
        answer_text=s.answer_text,
        ai_score=s.ai_score,
        instructor_score=s.instructor_score,
        final_score=s.final_score,
        max_score=s.max_score,
        feedback=s.feedback,
        criteria_breakdown=s.criteria_breakdown,
        duplicate_flag=s.duplicate_flag,
        duplicate_similarity=s.duplicate_similarity,
        duplicate_of=s.duplicate_of,
        instructor_note=s.instructor_note,
        is_approved=s.is_approved,
        status=s.status,
        submitted_at=s.submitted_at,
        evaluated_at=s.evaluated_at
    )


@router.post("/override", tags=["Instructor"])
async def override_submission(
    override: OverrideRequest,
    db: Session = Depends(get_db)
):
    """
    Instructor override for AI-assigned score.
    Mandatory component per problem statement requirements.
    """
    submission = db.query(Submission).filter(Submission.id == override.submission_id).first()
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")

    # Validate score within bounds
    if submission.max_score and override.instructor_score > submission.max_score:
        raise HTTPException(
            status_code=400,
            detail=f"Instructor score ({override.instructor_score}) exceeds max score ({submission.max_score})"
        )
    if override.instructor_score < 0:
        raise HTTPException(status_code=400, detail="Score cannot be negative")

    submission.instructor_score = override.instructor_score
    submission.instructor_note = override.instructor_note
    submission.override_by = override.override_by
    submission.override_at = datetime.utcnow()
    submission.is_approved = True
    submission.status = "overridden"

    db.commit()
    db.refresh(submission)

    return {
        "message": "Score overridden successfully",
        "submission_id": override.submission_id,
        "ai_score": submission.ai_score,
        "instructor_score": override.instructor_score,
        "final_score": submission.final_score,
        "max_score": submission.max_score
    }


@router.post("/approve/{submission_id}", tags=["Instructor"])
async def approve_submission(submission_id: str, db: Session = Depends(get_db)):
    """Instructor approves the AI-generated score without override."""
    submission = db.query(Submission).filter(Submission.id == submission_id).first()
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")

    submission.is_approved = True
    db.commit()
    return {"message": "Submission approved", "submission_id": submission_id}


@router.post("/ingest", tags=["Ingestion"])
async def ingest_submission(
    file: UploadFile = File(...),
    question_id: str = Form(...),
    rubric_id: str = Form(...),
    student_id: Optional[str] = Form(None),
    student_name: Optional[str] = Form(None),
    db: Session = Depends(get_db)
):
    """
    Upload a file submission (PDF, image, audio) for evaluation.
    Extracts text and evaluates automatically.
    """
    # Read file content
    file_content = await file.read()

    # Extract text from file
    extracted_text, file_type = await ingest_file(file_content, file.filename)

    if not extracted_text or len(extracted_text.strip()) < 5:
        raise HTTPException(
            status_code=422,
            detail="Could not extract sufficient text from the uploaded file."
        )

    # Create evaluate request
    eval_request = EvaluateRequest(
        question_id=question_id,
        rubric_id=rubric_id,
        answer_text=extracted_text,
        student_id=student_id,
        student_name=student_name
    )

    # Evaluate
    result = await evaluate_submission(eval_request, db)

    # Update file info on submission
    submission = db.query(Submission).filter(Submission.id == result.submission_id).first()
    if submission:
        submission.file_path = file.filename
        submission.file_type = file_type
        db.commit()

    return {
        **result.model_dump(),
        "extracted_text": extracted_text[:500] + "..." if len(extracted_text) > 500 else extracted_text,
        "file_type": file_type
    }


@router.delete("/submissions/{submission_id}", tags=["Submissions"])
async def delete_submission(submission_id: str, db: Session = Depends(get_db)):
    """Delete a submission."""
    submission = db.query(Submission).filter(Submission.id == submission_id).first()
    if not submission:
        raise HTTPException(status_code=404, detail="Submission not found")
    db.delete(submission)
    db.commit()
    return {"message": "Submission deleted"}
