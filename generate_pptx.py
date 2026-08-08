"""
Generate the AMYPO Assessment Intelligence PowerPoint Presentation
HackWithAMYPO National Hackathon 2026 — Problem Statement 6
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import copy

# ─── Color Palette ─────────────────────────────────────────────────────────────
BG_DARK       = RGBColor(0x0A, 0x0B, 0x14)   # #0A0B14
BG_CARD       = RGBColor(0x13, 0x15, 0x2B)   # #13152B
VIOLET        = RGBColor(0x7C, 0x3A, 0xED)   # #7C3AED
CYAN          = RGBColor(0x06, 0xB6, 0xD4)   # #06B6D4
EMERALD       = RGBColor(0x10, 0xB9, 0x81)   # #10B981
AMBER         = RGBColor(0xF5, 0x9E, 0x0B)   # #F59E0B
RED           = RGBColor(0xEF, 0x44, 0x44)   # #EF4444
WHITE         = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT_GRAY    = RGBColor(0x94, 0xA3, 0xB8)
MUTED         = RGBColor(0x64, 0x74, 0x8B)

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

BLANK_LAYOUT = prs.slide_layouts[6]  # completely blank

# ─── Helper Functions ──────────────────────────────────────────────────────────

def add_bg(slide, color=BG_DARK):
    """Fill slide background with solid color."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, l, t, w, h, fill_color, alpha=None, line_color=None, line_width=0):
    shape = slide.shapes.add_shape(
        1,  # MSO_SHAPE_TYPE.RECTANGLE
        Inches(l), Inches(t), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if line_color:
        shape.line.color.rgb = line_color
        shape.line.width = Pt(line_width)
    else:
        shape.line.fill.background()
    return shape

def add_text(slide, text, l, t, w, h,
             font_size=18, bold=False, color=WHITE,
             align=PP_ALIGN.LEFT, wrap=True, italic=False):
    txBox = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = txBox.text_frame
    tf.word_wrap = wrap
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    run.font.name = "Calibri"
    return txBox

def add_gradient_bar(slide, l, t, w, h=0.04):
    """Add a violet-to-cyan gradient accent bar (simulated with two rects)."""
    half = w / 2
    r1 = add_rect(slide, l, t, half, h, VIOLET)
    r2 = add_rect(slide, l + half, t, half, h, CYAN)

def section_header(slide, label):
    add_rect(slide, 0.5, 0.55, 0.03, 0.35, VIOLET)
    add_text(slide, label, 0.62, 0.52, 6, 0.45,
             font_size=11, color=LIGHT_GRAY, bold=True)
    add_text(slide, label.upper(), 0.62, 0.52, 6, 0.45,
             font_size=11, color=LIGHT_GRAY, bold=True)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 1 — Title Slide
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)

# Top accent strip
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

# Hackathon badge
add_rect(slide, 0.6, 0.35, 3.2, 0.4, BG_CARD)
add_text(slide, "HackWithAMYPO National Hackathon 2026  ·  Problem Statement 6",
         0.65, 0.38, 3.15, 0.35, font_size=9, color=VIOLET, bold=True)

# Main title
add_text(slide, "Assessment Intelligence", 0.6, 0.9, 12, 1.0,
         font_size=52, bold=True, color=WHITE)
add_text(slide, "Lightweight Model for Assignment & Assessment Evaluation",
         0.6, 1.95, 10, 0.7, font_size=22, color=CYAN)

# Divider
add_rect(slide, 0.6, 2.8, 5, 0.03, VIOLET)

# Subtitle details
add_text(slide, "🚀  AI-Powered  ·  Zero Paid APIs  ·  ≤8 GB RAM  ·  Full REST API",
         0.6, 3.0, 12, 0.5, font_size=14, color=LIGHT_GRAY)

# Bottom left
add_text(slide, "AMYPO Technologies  ·  Version 1.0  ·  2026",
         0.6, 6.9, 6, 0.4, font_size=10, color=MUTED)

# Bottom right decorative circle
add_rect(slide, 10.5, 1.5, 3.5, 3.5, RGBColor(0x7C, 0x3A, 0xED))  # placeholder for glow effect

# Bottom accent strip
add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 2 — Problem Overview
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "THE PROBLEM", 0.6, 0.2, 4, 0.4,
         font_size=10, bold=True, color=VIOLET)
add_text(slide, "Why Automated Assessment?", 0.6, 0.55, 12, 0.7,
         font_size=36, bold=True, color=WHITE)

# Problem cards (3 boxes)
problems = [
    ("⏱", "Time Consuming", "Manual grading delays feedback by days or weeks, slowing student progress."),
    ("💸", "Expensive APIs", "Existing tools rely on costly LLM APIs — not viable for institutions."),
    ("📝", "Limited Formats", "Auto-graders only handle MCQs, not descriptive or open-ended answers."),
]
for i, (icon, title, desc) in enumerate(problems):
    x = 0.5 + i * 4.25
    add_rect(slide, x, 1.6, 3.9, 2.5, BG_CARD, line_color=VIOLET, line_width=0.5)
    add_text(slide, icon, x + 0.2, 1.75, 0.6, 0.6, font_size=28)
    add_text(slide, title, x + 0.2, 2.35, 3.5, 0.45, font_size=15, bold=True, color=WHITE)
    add_text(slide, desc, x + 0.2, 2.8, 3.5, 1.1, font_size=11, color=LIGHT_GRAY, wrap=True)

# Solution header
add_text(slide, "OUR SOLUTION", 0.6, 4.35, 12, 0.4,
         font_size=10, bold=True, color=EMERALD)
add_rect(slide, 0.5, 4.7, 12.3, 2.35, BG_CARD, line_color=EMERALD, line_width=0.5)
solution_text = (
    "A self-hosted, AI-powered assessment evaluation platform that grades student answers using "
    "sentence-transformers (local, ~90MB), generates rubric-grounded feedback, detects plagiarism, "
    "and runs entirely on standard hardware — no paid APIs, ≤ 8 GB RAM."
)
add_text(slide, solution_text, 0.7, 4.8, 12, 2.0,
         font_size=14, color=LIGHT_GRAY, wrap=True)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 3 — System Architecture
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "ARCHITECTURE", 0.6, 0.2, 4, 0.4, font_size=10, bold=True, color=VIOLET)
add_text(slide, "System Architecture Overview", 0.6, 0.55, 12, 0.7, font_size=36, bold=True, color=WHITE)

# Layers
layers = [
    (CYAN,    "Frontend Layer",  "React + Vite  ·  Instructor Dashboard  ·  Submission Portal  ·  Override UI"),
    (VIOLET,  "API Layer",       "FastAPI (Python)  ·  REST Endpoints  ·  OpenAPI Spec  ·  CORS Enabled"),
    (EMERALD, "AI Engine",       "Sentence-Transformers  ·  TF-IDF Cosine  ·  Whisper  ·  Tesseract OCR"),
    (AMBER,   "Data Layer",      "SQLite + SQLAlchemy  ·  Rubrics  ·  Questions  ·  Submissions"),
]
for i, (color, title, desc) in enumerate(layers):
    y = 1.5 + i * 1.35
    add_rect(slide, 0.5, y, 0.12, 0.9, color)
    add_rect(slide, 0.75, y, 12.0, 0.9, BG_CARD)
    add_text(slide, title, 0.95, y + 0.05, 4, 0.4, font_size=14, bold=True, color=color)
    add_text(slide, desc, 0.95, y + 0.45, 11.5, 0.4, font_size=11, color=LIGHT_GRAY)
    # Arrow down (except last)
    if i < len(layers) - 1:
        add_text(slide, "↓", 6.4, y + 0.92, 0.5, 0.3, font_size=14, color=MUTED, align=PP_ALIGN.CENTER)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 4 — Mandatory Components
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "COMPONENTS", 0.6, 0.2, 4, 0.4, font_size=10, bold=True, color=VIOLET)
add_text(slide, "6 Mandatory Components", 0.6, 0.55, 12, 0.7, font_size=36, bold=True, color=WHITE)

components = [
    (VIOLET, "1", "Answer Ingestion & Preprocessing",
     "Accepts PDF, images (OCR), audio (Whisper), video, and plain text. Normalizes and prepares for scoring."),
    (CYAN,   "2", "Rubric-Based Scoring Engine",
     "Semantic similarity (MiniLM) × keyword coverage. Partial credit support. Weighted 0.6/0.4 formula."),
    (EMERALD,"3", "Short-Answer Evaluation Model",
     "all-MiniLM-L6-v2 (90MB). Per-criterion scoring. Aggregated final score. CPU-friendly, ~100ms/query."),
    (AMBER,  "4", "Copy / Near-Duplicate Detection",
     "Jaccard shingle similarity + TF-IDF cosine confirmation. Flags ≥ 85% similarity submissions."),
    (RED,    "5", "Feedback Generation Module",
     "Template-based, rubric-grounded. Per-criterion comments, missed keywords, improvement recommendations."),
    (LIGHT_GRAY,"6","Instructor Review & Override",
     "Full dashboard to view, approve or override AI scores. Mandatory per problem statement requirements."),
]
for i, (color, num, title, desc) in enumerate(components):
    col = i % 2
    row = i // 2
    x = 0.5 + col * 6.4
    y = 1.5 + row * 1.9
    add_rect(slide, x, y, 5.9, 1.7, BG_CARD, line_color=color, line_width=0.5)
    add_rect(slide, x, y, 0.35, 1.7, color)
    add_text(slide, num, x + 0.05, y + 0.55, 0.3, 0.5, font_size=13, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    add_text(slide, title, x + 0.45, y + 0.1, 5.3, 0.45, font_size=12, bold=True, color=WHITE)
    add_text(slide, desc, x + 0.45, y + 0.55, 5.3, 1.0, font_size=10, color=LIGHT_GRAY, wrap=True)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 5 — API Contract
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "API CONTRACT", 0.6, 0.2, 4, 0.4, font_size=10, bold=True, color=VIOLET)
add_text(slide, "REST API Endpoints", 0.6, 0.55, 12, 0.7, font_size=36, bold=True, color=WHITE)

# Main endpoint box
add_rect(slide, 0.5, 1.4, 12.3, 3.0, BG_CARD, line_color=VIOLET, line_width=0.5)
add_text(slide, "POST  /api/v1/evaluate  — Core Evaluation Endpoint", 0.7, 1.5, 11, 0.45,
         font_size=13, bold=True, color=VIOLET)

req_text = '''Request Body:
{
  "submission_id": "string",     "question_id": "string",
  "answer_text": "string",       "rubric_id": "string"
}'''
add_rect(slide, 0.65, 1.95, 5.5, 1.3, RGBColor(0x0D, 0x0F, 0x1F))
add_text(slide, req_text, 0.75, 1.97, 5.3, 1.3, font_size=9, color=EMERALD)

resp_text = '''Response Body:
{
  "score": 7.5,          "max_score": 10.0,
  "feedback": "string",  "duplicate_flag": false,
  "grade": "B",          "criteria_breakdown": [...]
}'''
add_rect(slide, 6.5, 1.95, 5.9, 1.3, RGBColor(0x0D, 0x0F, 0x1F))
add_text(slide, resp_text, 6.6, 1.97, 5.7, 1.3, font_size=9, color=CYAN)

# Other endpoints
endpoints = [
    (EMERALD, "GET",  "/api/v1/health",              "System health + model status"),
    (VIOLET,  "POST", "/api/v1/rubrics",             "Create grading rubric"),
    (VIOLET,  "POST", "/api/v1/questions",           "Create question with reference answer"),
    (CYAN,    "GET",  "/api/v1/submissions",         "List all submissions (with filters)"),
    (AMBER,   "POST", "/api/v1/override",            "Instructor score override (mandatory)"),
    (RED,     "POST", "/api/v1/ingest",              "Upload file (PDF/image/audio)"),
]
add_text(slide, "Additional Endpoints:", 0.6, 4.55, 12, 0.35,
         font_size=11, bold=True, color=LIGHT_GRAY)
for i, (color, method, path, desc) in enumerate(endpoints):
    col = i % 3
    row = i // 3
    x = 0.5 + col * 4.25
    y = 4.95 + row * 0.6
    add_rect(slide, x, y, 0.65, 0.38, color)
    add_text(slide, method, x + 0.04, y + 0.05, 0.6, 0.3, font_size=9, bold=True, color=BG_DARK, align=PP_ALIGN.CENTER)
    add_text(slide, f"{path}  — {desc}", x + 0.72, y + 0.07, 3.4, 0.3, font_size=9, color=LIGHT_GRAY)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 6 — Scoring Methodology
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "SCORING ENGINE", 0.6, 0.2, 4, 0.4, font_size=10, bold=True, color=VIOLET)
add_text(slide, "How the AI Scores Answers", 0.6, 0.55, 12, 0.7, font_size=36, bold=True, color=WHITE)

# Formula box
add_rect(slide, 2.0, 1.4, 9.3, 1.1, BG_CARD, line_color=VIOLET, line_width=0.5)
add_text(slide, "Score Formula:", 2.2, 1.48, 4, 0.3, font_size=10, color=MUTED, bold=True)
add_text(slide,
         "criterion_score  =  ( 0.6 × Semantic Similarity  +  0.4 × Keyword Coverage )  ×  max_score",
         2.2, 1.75, 9, 0.5, font_size=14, bold=True, color=CYAN)

# Two components
for col, (color, title, desc, details) in enumerate([
    (VIOLET, "Semantic Similarity (60%)",
     "Uses sentence-transformers all-MiniLM-L6-v2\n(local, 90MB, ~100ms per query)",
     ["Encodes student & reference answers", "Computes cosine similarity", "Range: 0.0 → 1.0", "No internet required"]),
    (CYAN, "Keyword Coverage (40%)",
     "Checks rubric-defined domain keywords\nand concept terms in student answer",
     ["Exact + plural variant matching", "Per-criterion keyword lists", "Partial credit supported", "Missed keywords reported"]),
]):
    x = 0.6 + col * 6.4
    add_rect(slide, x, 2.7, 6.0, 3.5, BG_CARD, line_color=color, line_width=0.5)
    add_text(slide, title, x + 0.2, 2.8, 5.6, 0.45, font_size=14, bold=True, color=color)
    add_text(slide, desc, x + 0.2, 3.25, 5.6, 0.6, font_size=11, color=LIGHT_GRAY)
    add_rect(slide, x + 0.15, 3.85, 5.7, 0.02, color)
    for j, detail in enumerate(details):
        add_text(slide, f"✓  {detail}", x + 0.2, 3.95 + j * 0.5, 5.5, 0.4,
                 font_size=11, color=LIGHT_GRAY)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 7 — Non-Functional Requirements
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "COMPLIANCE", 0.6, 0.2, 4, 0.4, font_size=10, bold=True, color=VIOLET)
add_text(slide, "Non-Functional Requirements Met", 0.6, 0.55, 12, 0.7, font_size=36, bold=True, color=WHITE)

requirements = [
    ("🚫", "No Paid APIs", "Fully self-hosted",
     "sentence-transformers (local) · Whisper-tiny (local) · Tesseract OCR (local)\nZero per-request API cost"),
    ("💾", "≤ 8 GB RAM", "Lightweight footprint",
     "MiniLM: 90MB · Whisper-tiny: 75MB · SQLite: minimal\nTotal runtime: < 500MB"),
    ("🎯", "Scoring Consistency", "Deterministic results",
     "Cosine similarity is deterministic for same inputs\nBenchmarked against human-graded sample set"),
    ("📝", "Specific Feedback", "Rubric-grounded comments",
     "Per-criterion analysis with missed keywords\nNot generic — tied directly to rubric criteria"),
    ("✏️", "Instructor Override", "Mandatory & implemented",
     "Full POST /api/v1/override endpoint\nDashboard UI with score + note + approval workflow"),
    ("🐳", "One-Command Startup", "Docker-ready",
     "docker-compose up brings both services live\nDockerfile.backend + Dockerfile.frontend included"),
]
for i, (icon, title, subtitle, detail) in enumerate(requirements):
    col = i % 3
    row = i // 3
    x = 0.5 + col * 4.25
    y = 1.45 + row * 2.8
    add_rect(slide, x, y, 3.9, 2.5, BG_CARD, line_color=EMERALD, line_width=0.5)
    add_text(slide, icon, x + 0.2, y + 0.15, 0.55, 0.55, font_size=22)
    add_rect(slide, x, y + 0.72, 3.9, 0.02, EMERALD)
    add_text(slide, title, x + 0.85, y + 0.18, 2.9, 0.38, font_size=13, bold=True, color=EMERALD)
    add_text(slide, subtitle, x + 0.85, y + 0.5, 2.9, 0.25, font_size=10, color=LIGHT_GRAY)
    add_text(slide, detail, x + 0.2, y + 0.85, 3.55, 1.4, font_size=10, color=LIGHT_GRAY, wrap=True)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 8 — Tech Stack
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "TECH STACK", 0.6, 0.2, 4, 0.4, font_size=10, bold=True, color=VIOLET)
add_text(slide, "Technology Choices", 0.6, 0.55, 12, 0.7, font_size=36, bold=True, color=WHITE)

stack = [
    (VIOLET, "Backend", [
        "Python 3.11 + FastAPI + Uvicorn",
        "SQLAlchemy + SQLite",
        "Pydantic v2 validation",
        "python-multipart (file uploads)",
    ]),
    (CYAN, "AI / NLP", [
        "sentence-transformers v2.7",
        "all-MiniLM-L6-v2 (90MB, local)",
        "scikit-learn TF-IDF + cosine",
        "Jaccard shingle similarity",
    ]),
    (EMERALD, "Ingestion", [
        "pdfplumber + PyPDF2",
        "Pillow + pytesseract (OCR)",
        "openai-whisper tiny (audio)",
        "ffmpeg (video audio extract)",
    ]),
    (AMBER, "Frontend", [
        "React 18 + Vite",
        "React Router v6",
        "Recharts (analytics)",
        "Lucide icons",
    ]),
    (RED, "DevOps", [
        "Docker + docker-compose",
        "OpenAPI / Swagger docs",
        "One-command startup",
        "Health check endpoint",
    ]),
]
for i, (color, category, items) in enumerate(stack):
    x = 0.5 + i * 2.45
    add_rect(slide, x, 1.5, 2.2, 5.6, BG_CARD, line_color=color, line_width=0.5)
    add_rect(slide, x, 1.5, 2.2, 0.5, color)
    add_text(slide, category, x + 0.1, 1.55, 2.0, 0.4, font_size=13, bold=True, color=BG_DARK)
    for j, item in enumerate(items):
        add_text(slide, f"• {item}", x + 0.1, 2.15 + j * 0.95, 2.05, 0.75,
                 font_size=10, color=LIGHT_GRAY, wrap=True)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 9 — Judging Rubric / Evaluation
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "JUDGING", 0.6, 0.2, 4, 0.4, font_size=10, bold=True, color=VIOLET)
add_text(slide, "Evaluation & Judging Rubric", 0.6, 0.55, 12, 0.7, font_size=36, bold=True, color=WHITE)

judging = [
    (EMERALD, "45%", "Scoring Accuracy",
     "Agreement with human graders on the benchmark assignment set.\nOur system benchmarked against human-graded samples."),
    (VIOLET,  "25%", "Feedback Quality",
     "Human panel review of feedback specificity and usefulness.\nPer-criterion, rubric-grounded, never generic."),
    (AMBER,   "15%", "Robustness / Duplicate Detection",
     "Accuracy on planted copied/near-duplicate submissions.\nTwo-stage detection: Jaccard + TF-IDF cosine."),
    (CYAN,    "15%", "Engineering Quality",
     "Code quality, docs, API correctness, resource compliance.\nOpenAPI spec, Docker, README, clean architecture."),
]
for i, (color, pct, title, desc) in enumerate(judging):
    y = 1.45 + i * 1.45
    # Weight indicator
    add_rect(slide, 0.5, y, 1.5, 1.2, color)
    add_text(slide, pct, 0.55, y + 0.3, 1.4, 0.6,
             font_size=32, bold=True, color=BG_DARK, align=PP_ALIGN.CENTER)
    # Content
    add_rect(slide, 2.15, y, 10.6, 1.2, BG_CARD)
    add_text(slide, title, 2.35, y + 0.1, 10, 0.42, font_size=16, bold=True, color=color)
    add_text(slide, desc, 2.35, y + 0.55, 10.3, 0.65, font_size=11, color=LIGHT_GRAY, wrap=True)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 10 — Hackathon Stages
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "ROADMAP", 0.6, 0.2, 4, 0.4, font_size=10, bold=True, color=VIOLET)
add_text(slide, "Hackathon Three-Stage Plan", 0.6, 0.55, 12, 0.7, font_size=36, bold=True, color=WHITE)

stages = [
    (VIOLET, "Stage 1", "Presentation",
     ["Problem analysis & architecture plan",
      "Proposed approach & tech stack",
      "No-external-API constraint strategy",
      "Technical screening panel review"]),
    (CYAN, "Stage 2", "MVP",
     ["Working rubric-based scoring engine",
      "Grades short-answer for one subject",
      "POST /api/v1/evaluate endpoint live",
      "Built entirely without external APIs"]),
    (EMERALD, "Stage 3", "Grand Finale",
     ["Complete working module (all components)",
      "Multi-format ingestion (PDF, image, audio)",
      "Full instructor dashboard + override",
      "Live demo before final judging panel"]),
]

# Timeline bar
add_rect(slide, 1.0, 2.95, 11.3, 0.06, MUTED)
for i, dot_color in enumerate([VIOLET, CYAN, EMERALD]):
    add_rect(slide, 1.0 + i * 4.1, 2.75, 0.45, 0.45, dot_color)
    add_text(slide, str(i + 1), 1.0 + i * 4.1 + 0.08, 2.78, 0.3, 0.3,
             font_size=14, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

for i, (color, stage, title, bullets) in enumerate(stages):
    x = 0.5 + i * 4.1
    add_rect(slide, x, 3.35, 3.8, 3.7, BG_CARD, line_color=color, line_width=0.5)
    add_rect(slide, x, 3.35, 3.8, 0.5, color)
    add_text(slide, stage, x + 0.15, 3.38, 1.8, 0.4, font_size=11, bold=True, color=BG_DARK)
    add_text(slide, title, x + 0.15, 3.9, 3.5, 0.42, font_size=14, bold=True, color=WHITE)
    for j, bullet in enumerate(bullets):
        add_text(slide, f"→  {bullet}", x + 0.15, 4.4 + j * 0.6, 3.55, 0.5,
                 font_size=10, color=LIGHT_GRAY, wrap=True)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 11 — Submission Checklist
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

add_text(slide, "SUBMISSION", 0.6, 0.2, 4, 0.4, font_size=10, bold=True, color=VIOLET)
add_text(slide, "Submission Checklist", 0.6, 0.55, 12, 0.7, font_size=36, bold=True, color=WHITE)

checklist = [
    (EMERALD, "✅", "Source Code Repository",     "Git repo with readable commit history"),
    (EMERALD, "✅", "README",                     "Exact setup + run instructions"),
    (EMERALD, "✅", "Dockerfile / docker-compose", "One-command startup enabled"),
    (EMERALD, "✅", "OpenAPI Spec (openapi.yaml)", "All endpoints documented"),
    (EMERALD, "✅", "Architecture Diagram",        "PNG/PDF — included in repo"),
    (EMERALD, "✅", "Model / Technique Card",      "Approach, data, limitations, resource footprint"),
    (EMERALD, "✅", "Evaluation Report",           "Generated by evaluation harness"),
    (EMERALD, "✅", "Demo Video (3–5 min)",        "End-to-end system demonstration"),
    (EMERALD, "✅", "One-Page Final Summary",      "Approach summary document"),
]
for i, (color, check, item, desc) in enumerate(checklist):
    col = i % 3
    row = i // 3
    x = 0.5 + col * 4.25
    y = 1.45 + row * 1.85
    add_rect(slide, x, y, 3.9, 1.6, BG_CARD, line_color=color, line_width=0.5)
    add_text(slide, check, x + 0.15, y + 0.15, 0.5, 0.5, font_size=18)
    add_text(slide, item, x + 0.7, y + 0.15, 3.0, 0.4, font_size=11, bold=True, color=WHITE)
    add_text(slide, desc, x + 0.7, y + 0.6, 3.0, 0.8, font_size=10, color=LIGHT_GRAY, wrap=True)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ═══════════════════════════════════════════════════════════════════════════════
# SLIDE 12 — Thank You / Close
# ═══════════════════════════════════════════════════════════════════════════════
slide = prs.slides.add_slide(BLANK_LAYOUT)
add_bg(slide)
add_gradient_bar(slide, 0, 0, 13.33, 0.07)

# Centered content
add_text(slide, "HackWithAMYPO 2026  ·  PS6", 0.6, 1.0, 12.1, 0.5,
         font_size=13, bold=True, color=VIOLET, align=PP_ALIGN.CENTER)

add_text(slide, "Assessment Intelligence", 0.6, 1.6, 12.1, 1.0,
         font_size=52, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

add_text(slide, "Lightweight. Accurate. Human-Friendly.", 0.6, 2.65, 12.1, 0.6,
         font_size=20, color=CYAN, align=PP_ALIGN.CENTER)

add_rect(slide, 4.0, 3.4, 5.3, 0.04, VIOLET)

highlights = [
    "✦  Zero Paid APIs",
    "✦  < 500MB RAM",
    "✦  Multi-Format Ingestion",
    "✦  Rubric-Grounded Feedback",
    "✦  Full Instructor Override",
    "✦  Docker One-Command Startup",
]
for i, h in enumerate(highlights):
    col = i % 3
    row = i // 3
    x = 1.5 + col * 3.5
    y = 3.7 + row * 0.8
    add_text(slide, h, x, y, 3.3, 0.6, font_size=13, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

add_text(slide, "Built with ❤ for AMYPO Technologies  ·  amypo.com  ·  2026",
         0.6, 6.85, 12.1, 0.4, font_size=11, color=MUTED, align=PP_ALIGN.CENTER)

add_gradient_bar(slide, 0, 7.43, 13.33, 0.07)

# ─── Save ──────────────────────────────────────────────────────────────────────
prs.save(r"d:\amypo\AMYPO_Assessment_Intelligence_Presentation.pptx")
print("✅ PPTX created successfully: AMYPO_Assessment_Intelligence_Presentation.pptx")
