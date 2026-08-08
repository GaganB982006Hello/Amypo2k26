"""
Evaluate Router — Core Assessment Evaluation Endpoint
POST /api/v1/evaluate
"""
import uuid
from datetime import datetime
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from database import get_db
from models import Rubric, Question, Submission
from schemas import EvaluateRequest, EvaluateResponse, CriterionResult
from services import scoring, duplicate, feedback

router = APIRouter()


@router.post("/evaluate", response_model=EvaluateResponse, tags=["Evaluation"])
async def evaluate_submission(
    request: EvaluateRequest,
    db: Session = Depends(get_db)
):
    """
    Official evaluation endpoint (per problem statement API contract).
    Scores a student answer against a rubric and returns structured feedback.
    """
    # Validate question exists
    question = db.query(Question).filter(Question.id == request.question_id).first()
    if not question:
        raise HTTPException(status_code=404, detail=f"Question '{request.question_id}' not found")

    # Validate rubric exists
    rubric = db.query(Rubric).filter(Rubric.id == request.rubric_id).first()
    if not rubric:
        raise HTTPException(status_code=404, detail=f"Rubric '{request.rubric_id}' not found")

    # Check for duplicates against existing submissions for same question
    existing_submissions = db.query(Submission).filter(
        Submission.question_id == request.question_id,
        Submission.status != "pending"
    ).all()

    existing_pool = [(s.id, s.answer_text) for s in existing_submissions]
    is_dup, dup_similarity, dup_of = duplicate.check_duplicate(request.answer_text, existing_pool)

    # Run rubric-based scoring
    eval_result = scoring.evaluate_submission(
        student_answer=request.answer_text,
        reference_answer=question.reference_answer,
        criteria=rubric.criteria,
        total_max_score=rubric.total_max_score
    )

    # Generate detailed feedback
    detailed_feedback = feedback.generate_submission_feedback(
        criteria_results=eval_result["criteria_results"],
        total_score=eval_result["total_score"],
        max_score=eval_result["max_score"],
        percentage=eval_result["percentage"],
        grade=eval_result["grade"],
        question_text=question.question_text
    )

    # Build or update submission record
    submission_id = request.submission_id or str(uuid.uuid4())
    existing_sub = db.query(Submission).filter(Submission.id == submission_id).first()

    if existing_sub:
        sub = existing_sub
        sub.answer_text = request.answer_text
        sub.ai_score = eval_result["total_score"]
        sub.max_score = eval_result["max_score"]
        sub.feedback = detailed_feedback
        sub.criteria_breakdown = eval_result["criteria_results"]
        sub.duplicate_flag = is_dup
        sub.duplicate_similarity = dup_similarity
        sub.duplicate_of = dup_of
        sub.status = "evaluated"
        sub.evaluated_at = datetime.utcnow()
    else:
        sub = Submission(
            id=submission_id,
            question_id=request.question_id,
            rubric_id=request.rubric_id,
            student_id=request.student_id,
            student_name=request.student_name,
            answer_text=request.answer_text,
            ai_score=eval_result["total_score"],
            max_score=eval_result["max_score"],
            feedback=detailed_feedback,
            criteria_breakdown=eval_result["criteria_results"],
            duplicate_flag=is_dup,
            duplicate_similarity=dup_similarity,
            duplicate_of=dup_of,
            status="evaluated",
            evaluated_at=datetime.utcnow()
        )
        db.add(sub)

    db.commit()
    db.refresh(sub)

    # Build response
    criteria_results = [
        CriterionResult(**r) for r in eval_result["criteria_results"]
    ]

    return EvaluateResponse(
        submission_id=submission_id,
        score=eval_result["total_score"],
        max_score=eval_result["max_score"],
        percentage=eval_result["percentage"],
        grade=eval_result["grade"],
        feedback=detailed_feedback,
        duplicate_flag=is_dup,
        duplicate_similarity=dup_similarity,
        duplicate_of=dup_of,
        criteria_breakdown=criteria_results
    )
