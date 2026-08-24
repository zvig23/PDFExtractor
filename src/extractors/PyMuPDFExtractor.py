import time
from pathlib import Path

import fitz

from src.extractors.BaseExtractor import BaseExtractor
from src.extractors.modules.schemes import ExtractionResult, PageResult


class PyMuPDFExtractor(BaseExtractor):

    name = "pymupdf"

    def supports_tables(self) -> bool:
        return True

    def supports_ocr(self) -> bool:
        return True

    def extract(self, pdf_path: Path) -> ExtractionResult:

        start_time = time.perf_counter()

        pages = []

        with fitz.open(pdf_path) as document:

            for page_number, page in enumerate(document):

                text = page.get_text("text")

                pages.append(
                    PageResult(
                        page_number=page_number,
                        text=text,
                    )
                )

        elapsed = time.perf_counter() - start_time

        return ExtractionResult(
            document_id=pdf_path.stem,
            extractor=self.name,
            pages=pages,
            processing_time=elapsed,
        )