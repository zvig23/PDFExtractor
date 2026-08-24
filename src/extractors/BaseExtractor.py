from abc import ABC, abstractmethod
from pathlib import Path

from src.extractors.modules.schemes import ExtractionResult


class BaseExtractor(ABC):
    """
    Base interface for all PDF extraction implementations.

    Every extractor must:
    1. Accept a PDF path.
    2. Extract its content.
    3. Return a standardized ExtractionResult.
    """

    name: str = "base"

    def __init__(self):
        pass

    @abstractmethod
    def extract(self, pdf_path: Path) -> ExtractionResult:
        """
        Extract content from a PDF.

        Args:
            pdf_path: Path to the PDF file.

        Returns:
            ExtractionResult containing the extracted content.
        """
        raise NotImplementedError

    def supports_ocr(self) -> bool:
        """Whether this extractor supports OCR."""
        return False

    def supports_tables(self) -> bool:
        """Whether this extractor supports table extraction."""
        return False