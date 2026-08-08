"""
AMYPO Assessment Evaluation System
Database Models
"""
from sqlalchemy import (
    Column, String, Float, Integer, Boolean, Text, DateTime, ForeignKey, JSON
)
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime
import uuid

Base = declarative_base()


def gen_uuid():
    return str(uuid.uuid4())


class Rubric(Base):
    __tablename__ = "rubrics"

    id = Column(String, primary_key=True, default=gen_uuid)
    name = Column(String, nullable=False)
    subject = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    criteria = Column(JSON, nullable=False)  # list of {name, description, max_score, keywords}
    total_max_score = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    questions = relationship("Question", back_populates="rubric")


class Question(Base):
    __tablename__ = "questions"

    id = Column(String, primary_key=True, default=gen_uuid)
    rubric_id = Column(String, ForeignKey("rubrics.id"), nullable=False)
    question_text = Column(Text, nullable=False)
    reference_answer = Column(Text, nullable=False)
    subject = Column(String, nullable=False)
    difficulty = Column(String, default="medium")  # easy, medium, hard
    created_at = Column(DateTime, default=datetime.utcnow)

    rubric = relationship("Rubric", back_populates="questions")
    submissions = relationship("Submission", back_populates="question")


class Submission(Base):
    __tablename__ = "submissions"

    id = Column(String, primary_key=True, default=gen_uuid)
    question_id = Column(String, ForeignKey("questions.id"), nullable=False)
    rubric_id = Column(String, ForeignKey("rubrics.id"), nullable=False)
    student_id = Column(String, nullable=True)
    student_name = Column(String, nullable=True)
    answer_text = Column(Text, nullable=False)
    file_path = Column(String, nullable=True)
    file_type = Column(String, nullable=True)  # text, pdf, image, audio, video

    # Scoring results
    ai_score = Column(Float, nullable=True)
    max_score = Column(Float, nullable=True)
    feedback = Column(Text, nullable=True)
    criteria_breakdown = Column(JSON, nullable=True)
    duplicate_flag = Column(Boolean, default=False)
    duplicate_similarity = Column(Float, default=0.0)
    duplicate_of = Column(String, nullable=True)  # submission_id of original

    # Instructor override
    instructor_score = Column(Float, nullable=True)
    instructor_note = Column(Text, nullable=True)
    override_by = Column(String, nullable=True)
    override_at = Column(DateTime, nullable=True)
    is_approved = Column(Boolean, default=False)

    status = Column(String, default="pending")  # pending, evaluated, overridden
    submitted_at = Column(DateTime, default=datetime.utcnow)
    evaluated_at = Column(DateTime, nullable=True)

    question = relationship("Question", back_populates="submissions")

    @property
    def final_score(self):
        """Returns instructor score if overridden, else AI score"""
        return self.instructor_score if self.instructor_score is not None else self.ai_score
