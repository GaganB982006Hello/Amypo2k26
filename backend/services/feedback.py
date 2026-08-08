"""
Feedback Generation Module

Generates specific, rubric-grounded feedback for student submissions.
No LLM dependency — uses template-based generation with criterion analysis.
"""
from typing import List, Dict, Any


GRADE_MESSAGES = {
    "A+": "Outstanding performance! Your answer demonstrates exceptional understanding and precision.",
    "A": "Excellent work! Your response thoroughly addresses all key concepts.",
    "B": "Good submission. You demonstrate solid understanding with minor areas for improvement.",
    "C": "Satisfactory response. You show foundational understanding but need to develop deeper insights.",
    "D": "Your submission meets minimum requirements but requires significant improvement.",
    "F": "Your response does not meet the minimum requirements. Please review the course material and resubmit."
}

IMPROVEMENT_TEMPLATES = {
    "keywords": "To improve your score on '{criterion}', make sure to discuss the following concepts: {keywords}.",
    "depth": "Your explanation of '{criterion}' would benefit from greater depth and specificity.",
    "alignment": "Align your answer more closely with the rubric criteria for '{criterion}': {description}.",
    "structure": "Consider structuring your answer to directly address each aspect of '{criterion}'.",
}


def generate_submission_feedback(
    criteria_results: List[Dict[str, Any]],
    total_score: float,
    max_score: float,
    percentage: float,
    grade: str,
    question_text: str = ""
) -> str:
    """
    Generate comprehensive, specific feedback for a submission.
    """
    lines = []

    # Header
    lines.append(f"## Assessment Feedback")
    lines.append(f"**Score:** {total_score}/{max_score} ({percentage:.1f}%) — Grade: {grade}")
    lines.append("")

    # Grade summary
    lines.append(GRADE_MESSAGES.get(grade, ""))
    lines.append("")

    # Per-criterion breakdown
    lines.append("### Criterion-by-Criterion Analysis")
    lines.append("")

    for result in criteria_results:
        c_name = result["criterion_name"]
        c_score = result["score"]
        c_max = result["max_score"]
        c_pct = (c_score / c_max * 100) if c_max > 0 else 0
        c_feedback = result.get("feedback", "")
        missed_kw = result.get("missed_keywords", [])

        # Criterion header with score badge
        if c_pct >= 85:
            badge = "✅ Excellent"
        elif c_pct >= 70:
            badge = "🟢 Good"
        elif c_pct >= 50:
            badge = "🟡 Partial"
        elif c_pct >= 25:
            badge = "🟠 Weak"
        else:
            badge = "🔴 Insufficient"

        lines.append(f"**{c_name}** — {c_score}/{c_max} pts [{badge}]")
        lines.append(c_feedback)

        if missed_kw:
            lines.append(f"*Suggested concepts to include:* {', '.join(missed_kw[:6])}")
        lines.append("")

    # Areas of strength
    strong = [r for r in criteria_results if r["score"] / r["max_score"] >= 0.75]
    if strong:
        strong_names = ", ".join(f'"{r["criterion_name"]}"' for r in strong)
        lines.append(f"### ✨ Strengths")
        lines.append(f"You performed well in: {strong_names}. Keep building on these foundations.")
        lines.append("")

    # Priority improvements
    weak = [r for r in criteria_results if r["score"] / r["max_score"] < 0.6]
    if weak:
        lines.append("### 📚 Priority Improvements")
        for w in weak:
            w_pct = (w["score"] / w["max_score"] * 100) if w["max_score"] > 0 else 0
            lines.append(f"- **{w['criterion_name']}** ({w_pct:.0f}%): {w.get('feedback', '')}")
        lines.append("")

    # General recommendations
    lines.append("### 💡 Recommendations")
    if percentage < 60:
        lines.append("- Re-read the relevant course sections and take notes on key terminology.")
        lines.append("- Practice writing structured answers that directly address each rubric criterion.")
        lines.append("- Review sample answers to understand the expected level of detail.")
    elif percentage < 80:
        lines.append("- Expand your answers to include more technical depth and specific examples.")
        lines.append("- Ensure you address every aspect of the question before finalizing.")
        lines.append("- Use domain-specific terminology to demonstrate precise understanding.")
    else:
        lines.append("- Continue this level of depth and precision in future assessments.")
        lines.append("- Consider exploring advanced topics related to the areas you excelled in.")

    return "\n".join(lines)


def generate_simple_feedback(score: float, max_score: float) -> str:
    """Generate simple one-line feedback (for API brevity)."""
    percentage = (score / max_score * 100) if max_score > 0 else 0
    if percentage >= 90:
        return f"Excellent answer ({percentage:.0f}%). Demonstrates comprehensive understanding."
    elif percentage >= 75:
        return f"Good answer ({percentage:.0f}%). Shows solid understanding with minor gaps."
    elif percentage >= 60:
        return f"Adequate answer ({percentage:.0f}%). Covers basics but lacks depth in key areas."
    elif percentage >= 40:
        return f"Partial answer ({percentage:.0f}%). Significant gaps in understanding detected."
    else:
        return f"Insufficient answer ({percentage:.0f}%). Does not meet the minimum requirements."
