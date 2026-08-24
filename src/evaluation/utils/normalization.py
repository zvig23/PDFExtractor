import re


def normalize_hebrew_text(text: str) -> str:
    """
    Normalize text before calculating CER.

    The goal is to remove formatting-related differences
    while preserving actual OCR errors.
    """

    # Normalize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Remove zero-width characters
    text = re.sub(r"[\u200b-\u200f\u202a-\u202e]", "", text)

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    # Remove leading/trailing whitespace
    text = text.strip()

    return text