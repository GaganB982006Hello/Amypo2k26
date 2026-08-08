"""
Duplicate Detection Service

Uses two-stage approach:
1. MinHash LSH for fast approximate detection
2. TF-IDF cosine similarity for confirmation

Threshold: >= 0.85 similarity flags as duplicate
"""
import logging
from typing import List, Tuple, Optional
import re
from collections import Counter
import math

logger = logging.getLogger(__name__)

DUPLICATE_THRESHOLD = 0.85


def _normalize_text(text: str) -> str:
    """Normalize text for comparison."""
    text = text.lower()
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def _get_shingles(text: str, k: int = 3) -> set:
    """Get k-shingles (k-grams of words) from text."""
    words = text.split()
    if len(words) < k:
        return set(words)
    return set(' '.join(words[i:i+k]) for i in range(len(words) - k + 1))


def jaccard_similarity(set1: set, set2: set) -> float:
    """Compute Jaccard similarity between two sets."""
    if not set1 or not set2:
        return 0.0
    intersection = len(set1 & set2)
    union = len(set1 | set2)
    return intersection / union if union > 0 else 0.0


def _tokenize(text: str) -> List[str]:
    normalized = _normalize_text(text)
    return normalized.split() if normalized else []


def _build_tfidf_vectors(text1: str, text2: str) -> Tuple[Counter, Counter, List[str]]:
    tokens1 = _tokenize(text1)
    tokens2 = _tokenize(text2)
    vocab = sorted(set(tokens1 + tokens2))
    if not vocab:
        return Counter(), Counter(), []

    counts1 = Counter(tokens1)
    counts2 = Counter(tokens2)
    doc_freq = Counter()
    for token in vocab:
        if token in counts1:
            doc_freq[token] += 1
        if token in counts2:
            doc_freq[token] += 1

    num_docs = 2
    idf = {token: math.log((1 + num_docs) / (1 + doc_freq[token])) + 1.0 for token in vocab}

    vector1 = Counter({token: counts1[token] * idf[token] for token in counts1})
    vector2 = Counter({token: counts2[token] * idf[token] for token in counts2})
    return vector1, vector2, vocab


def tfidf_cosine_similarity(text1: str, text2: str) -> float:
    """Compute TF-IDF cosine similarity between two texts without sklearn."""
    try:
        vector1, vector2, _ = _build_tfidf_vectors(text1, text2)
        if not vector1 or not vector2:
            return 0.0

        dot = sum(vector1[token] * vector2[token] for token in vector1.keys() & vector2.keys())
        norm1 = math.sqrt(sum(value * value for value in vector1.values()))
        norm2 = math.sqrt(sum(value * value for value in vector2.values()))
        if norm1 == 0 or norm2 == 0:
            return 0.0
        return float(dot / (norm1 * norm2))
    except Exception as e:
        logger.warning(f"TF-IDF similarity failed: {e}")
        s1 = _get_shingles(_normalize_text(text1))
        s2 = _get_shingles(_normalize_text(text2))
        return jaccard_similarity(s1, s2)


def check_duplicate(
    new_answer: str,
    existing_submissions: List[Tuple[str, str]]  # List of (submission_id, answer_text)
) -> Tuple[bool, float, Optional[str]]:
    """
    Check if a new answer is a duplicate of any existing submission.

    Args:
        new_answer: The new student answer to check
        existing_submissions: List of (submission_id, answer_text) tuples

    Returns:
        (is_duplicate, max_similarity_score, original_submission_id)
    """
    if not existing_submissions:
        return False, 0.0, None

    norm_new = _normalize_text(new_answer)
    shingles_new = _get_shingles(norm_new)

    max_sim = 0.0
    most_similar_id = None

    for sub_id, existing_text in existing_submissions:
        norm_existing = _normalize_text(existing_text)

        # Stage 1: Fast Jaccard similarity on shingles
        shingles_existing = _get_shingles(norm_existing)
        jaccard_sim = jaccard_similarity(shingles_new, shingles_existing)

        # If Jaccard is above 0.5, do more expensive TF-IDF check
        if jaccard_sim >= 0.5:
            tfidf_sim = tfidf_cosine_similarity(new_answer, existing_text)
            # Use max of both metrics
            sim = max(jaccard_sim, tfidf_sim)
        else:
            sim = jaccard_sim

        if sim > max_sim:
            max_sim = sim
            most_similar_id = sub_id

    is_duplicate = max_sim >= DUPLICATE_THRESHOLD

    return is_duplicate, round(max_sim, 4), most_similar_id if is_duplicate else None


def batch_check_duplicates(
    submissions: List[Tuple[str, str]]  # List of (submission_id, answer_text)
) -> List[Tuple[str, bool, float, Optional[str]]]:
    """
    Check all submissions for duplicates against each other.

    Returns:
        List of (submission_id, is_duplicate, max_similarity, original_id)
    """
    results = []

    for i, (sub_id, answer) in enumerate(submissions):
        # Check against all previous submissions
        previous = submissions[:i]
        is_dup, sim, orig_id = check_duplicate(answer, previous)
        results.append((sub_id, is_dup, sim, orig_id))

    return results
