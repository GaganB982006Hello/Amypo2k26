"""
Scoring Service — Rubric-Based Assessment Scoring Engine

Uses sentence-transformers (all-MiniLM-L6-v2) for semantic similarity.
No paid APIs — runs entirely locally.

Scoring formula:
  criterion_score = (0.6 × semantic_similarity + 0.4 × keyword_coverage) × max_score
"""
import logging
from typing import List, Dict, Any, Optional
import numpy as np

logger = logging.getLogger(__name__)

# Lazy-load the model to avoid startup delay
_model = None
_model_loaded = False


def get_model():
    global _model, _model_loaded
    if _model is None:
        try:
            from sentence_transformers import SentenceTransformer
            logger.info("Loading sentence-transformers model (all-MiniLM-L6-v2)...")
            _model = SentenceTransformer("all-MiniLM-L6-v2")
            _model_loaded = True
            logger.info("Model loaded successfully.")
        except Exception as e:
            logger.warning(f"Could not load sentence-transformers: {e}. Using fallback scoring.")
            _model = None
            _model_loaded = False
    return _model


def is_model_loaded() -> bool:
    return _model_loaded


def cosine_similarity(v1: np.ndarray, v2: np.ndarray) -> float:
    """Compute cosine similarity between two vectors."""
    norm1 = np.linalg.norm(v1)
    norm2 = np.linalg.norm(v2)
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return float(np.dot(v1, v2) / (norm1 * norm2))


def compute_semantic_similarity(text1: str, text2: str) -> float:
    """
    Compute semantic similarity between two texts using sentence-transformers.
    Falls back to simple word overlap if model not available.
    """
    model = get_model()
    if model is None:
        # Fallback: Jaccard similarity on words
        words1 = set(text1.lower().split())
        words2 = set(text2.lower().split())
        if not words1 or not words2:
            return 0.0
        return len(words1 & words2) / len(words1 | words2)

    try:
        embeddings = model.encode([text1, text2])
        return max(0.0, min(1.0, cosine_similarity(embeddings[0], embeddings[1])))
    except Exception as e:
        logger.warning(f"Semantic similarity failed: {e}")
        return 0.0


def compute_keyword_coverage(answer: str, keywords: List[str]) -> tuple[float, List[str]]:
    """
    Compute what fraction of rubric keywords are present in the answer.
    Returns (coverage_ratio, missed_keywords).
    """
    if not keywords:
        return 1.0, []

    answer_lower = answer.lower()
    missed = []
    found = 0

    for kw in keywords:
        # Check for keyword or its plural/variant forms
        kw_lower = kw.lower()
        if kw_lower in answer_lower or kw_lower + "s" in answer_lower:
            found += 1
        else:
            missed.append(kw)

    return found / len(keywords), missed


def score_criterion(
    student_answer: str,
    reference_answer: str,
    criterion: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Score a single rubric criterion.

    Returns:
        criterion_name, score, max_score, semantic_score, keyword_coverage,
        feedback, missed_keywords
    """
    max_score = float(criterion.get("max_score", 1.0))
    keywords = criterion.get("keywords", [])
    criterion_name = criterion.get("name", "Criterion")
    description = criterion.get("description", "")

    # Semantic similarity score
    semantic_sim = compute_semantic_similarity(student_answer, reference_answer)

    # Keyword coverage
    kw_coverage, missed_keywords = compute_keyword_coverage(student_answer, keywords)

    # Weighted combined score
    combined = (0.6 * semantic_sim) + (0.4 * kw_coverage)
    raw_score = combined * max_score

    # Apply partial credit: minimum 0, maximum max_score
    score = max(0.0, min(max_score, round(raw_score, 2)))

    # Generate criterion-level feedback
    feedback = _generate_criterion_feedback(
        criterion_name, description, semantic_sim, kw_coverage, missed_keywords, score, max_score
    )

    return {
        "criterion_name": criterion_name,
        "score": score,
        "max_score": max_score,
        "semantic_score": round(semantic_sim, 3),
        "keyword_coverage": round(kw_coverage, 3),
        "feedback": feedback,
        "missed_keywords": missed_keywords
    }


def evaluate_submission(
    student_answer: str,
    reference_answer: str,
    criteria: List[Dict[str, Any]],
    total_max_score: float
) -> Dict[str, Any]:
    """
    Full rubric-based evaluation of a student answer.
    """
    if not student_answer or not student_answer.strip():
        return {
            "total_score": 0.0,
            "max_score": total_max_score,
            "criteria_results": [],
            "overall_feedback": "No answer was provided.",
            "grade": "F"
        }

    criteria_results = []
    total_score = 0.0

    for criterion in criteria:
        result = score_criterion(student_answer, reference_answer, criterion)
        criteria_results.append(result)
        total_score += result["score"]

    total_score = round(min(total_score, total_max_score), 2)
    percentage = (total_score / total_max_score * 100) if total_max_score > 0 else 0
    grade = _compute_grade(percentage)

    overall_feedback = _generate_overall_feedback(
        criteria_results, total_score, total_max_score, percentage
    )

    return {
        "total_score": total_score,
        "max_score": total_max_score,
        "percentage": round(percentage, 1),
        "criteria_results": criteria_results,
        "overall_feedback": overall_feedback,
        "grade": grade
    }


def _generate_criterion_feedback(
    name: str, description: str, semantic_sim: float,
    kw_coverage: float, missed_keywords: List[str],
    score: float, max_score: float
) -> str:
    """Generate specific, rubric-grounded feedback for a criterion."""
    percentage = (score / max_score * 100) if max_score > 0 else 0

    if percentage >= 85:
        quality = "excellent"
        opener = f"Outstanding work on '{name}'."
    elif percentage >= 70:
        quality = "good"
        opener = f"Good understanding shown for '{name}'."
    elif percentage >= 50:
        quality = "adequate"
        opener = f"Your response partially addresses '{name}'."
    elif percentage >= 25:
        quality = "weak"
        opener = f"Your answer shows limited coverage of '{name}'."
    else:
        quality = "insufficient"
        opener = f"Your answer does not adequately address '{name}'."

    parts = [opener]

    if semantic_sim >= 0.7:
        parts.append("Your answer aligns well with the expected response.")
    elif semantic_sim >= 0.45:
        parts.append("Your answer is partially aligned with the expected approach.")
    else:
        parts.append(f"Your response diverges from the expected approach. Focus on: {description}")

    if missed_keywords:
        kw_list = ", ".join(f"'{k}'" for k in missed_keywords[:5])
        parts.append(f"Key concepts missing from your answer: {kw_list}.")

    return " ".join(parts)


def _generate_overall_feedback(
    criteria_results: List[Dict], total_score: float,
    max_score: float, percentage: float
) -> str:
    """Generate a comprehensive overall feedback message."""
    if percentage >= 90:
        summary = "Exceptional submission! Your answer demonstrates thorough understanding and precise articulation of the core concepts."
    elif percentage >= 75:
        summary = "Strong submission overall. You have a solid grasp of the material with minor gaps to address."
    elif percentage >= 60:
        summary = "Your submission shows a foundational understanding, but there are significant gaps that need attention."
    elif percentage >= 40:
        summary = "Your submission demonstrates partial understanding. Several key areas require deeper study and more precise responses."
    else:
        summary = "Your submission needs substantial improvement. Review the core concepts and study the reference materials more carefully."

    # Add improvement recommendations
    weak_criteria = [r for r in criteria_results if r["score"] / r["max_score"] < 0.6]
    if weak_criteria:
        focus_areas = ", ".join(f"'{r['criterion_name']}'" for r in weak_criteria[:3])
        summary += f" Priority improvement areas: {focus_areas}."

    # Score summary
    summary += f" Total Score: {total_score}/{max_score} ({percentage:.1f}%)."

    return summary


def _compute_grade(percentage: float) -> str:
    """Compute letter grade from percentage."""
    if percentage >= 90: return "A+"
    if percentage >= 80: return "A"
    if percentage >= 70: return "B"
    if percentage >= 60: return "C"
    if percentage >= 50: return "D"
    return "F"
