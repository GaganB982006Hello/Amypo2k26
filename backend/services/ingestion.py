"""
Answer Ingestion & Preprocessing Module

Handles:
- Plain text
- PDF documents
- Images (with OCR via Tesseract)
- Audio files (with local Whisper transcription)
- Text normalization/preprocessing
"""
import logging
import os
import re
from pathlib import Path
from typing import Optional, Tuple

logger = logging.getLogger(__name__)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


def extract_text_from_pdf(file_path: str) -> str:
    """Extract text from PDF using pdfplumber."""
    try:
        import pdfplumber
        text_parts = []
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
        return "\n".join(text_parts)
    except Exception as e:
        logger.warning(f"pdfplumber failed ({e}), trying PyPDF2...")
        try:
            import PyPDF2
            with open(file_path, 'rb') as f:
                reader = PyPDF2.PdfReader(f)
                return "\n".join(page.extract_text() or "" for page in reader.pages)
        except Exception as e2:
            logger.error(f"PDF extraction failed: {e2}")
            return ""


def extract_text_from_image(file_path: str) -> str:
    """Extract text from image using Tesseract OCR."""
    try:
        from PIL import Image
        import pytesseract

        image = Image.open(file_path)
        # Convert to grayscale for better OCR accuracy
        image = image.convert("L")
        text = pytesseract.image_to_string(image, config='--psm 6')
        return text.strip()
    except Exception as e:
        logger.error(f"OCR extraction failed: {e}")
        return ""


def extract_text_from_audio(file_path: str) -> str:
    """Transcribe audio using local Whisper (tiny model — ~75MB, fast)."""
    try:
        import whisper
        logger.info("Loading Whisper tiny model for audio transcription...")
        model = whisper.load_model("tiny")
        result = model.transcribe(file_path)
        return result.get("text", "").strip()
    except Exception as e:
        logger.error(f"Audio transcription failed: {e}")
        return "[Audio transcription unavailable]"


def preprocess_text(text: str) -> str:
    """
    Normalize and clean extracted text.
    - Remove extra whitespace
    - Fix common OCR artifacts
    - Preserve sentence structure
    """
    if not text:
        return ""

    # Remove extra whitespace and newlines
    text = re.sub(r'\n+', ' ', text)
    text = re.sub(r'\s+', ' ', text)

    # Fix common OCR artifacts
    text = re.sub(r'[|]', 'I', text)  # pipe often OCR'd as I
    text = re.sub(r'0(?=[a-zA-Z])', 'O', text)  # 0 before letter

    return text.strip()


def get_file_type(filename: str) -> str:
    """Determine file type from extension."""
    ext = Path(filename).suffix.lower()
    if ext == '.pdf':
        return 'pdf'
    elif ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp']:
        return 'image'
    elif ext in ['.mp3', '.wav', '.m4a', '.ogg', '.flac']:
        return 'audio'
    elif ext in ['.mp4', '.avi', '.mov', '.mkv']:
        return 'video'
    else:
        return 'text'


async def ingest_file(file_content: bytes, filename: str) -> Tuple[str, str]:
    """
    Save uploaded file and extract text from it.

    Returns:
        (extracted_text, file_type)
    """
    file_type = get_file_type(filename)
    file_path = UPLOAD_DIR / filename

    # Save file
    with open(file_path, 'wb') as f:
        f.write(file_content)

    # Extract text based on type
    if file_type == 'pdf':
        text = extract_text_from_pdf(str(file_path))
    elif file_type == 'image':
        text = extract_text_from_image(str(file_path))
    elif file_type == 'audio':
        text = extract_text_from_audio(str(file_path))
    elif file_type == 'video':
        # Extract audio from video first
        logger.info("Video submission: extracting audio track...")
        try:
            audio_path = str(file_path) + ".wav"
            os.system(f'ffmpeg -i "{file_path}" -ar 16000 -ac 1 "{audio_path}" -y -loglevel quiet')
            text = extract_text_from_audio(audio_path)
        except Exception as e:
            logger.error(f"Video audio extraction failed: {e}")
            text = "[Video transcription unavailable]"
    else:
        text = file_content.decode('utf-8', errors='replace')

    return preprocess_text(text), file_type
