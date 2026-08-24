import time
from pathlib import Path

import pdfplumber
from src.extractors.BaseExtractor import BaseExtractor
from src.extractors.modules.schemes import ExtractionResult, PageResult


class PDFPlumberExtractor(BaseExtractor):

    name = "pdfplumber"

    def supports_tables(self) -> bool:
        return True

    def supports_ocr(self) -> bool:
        return False

    def extract(self, pdf_path: Path) -> ExtractionResult:

        start_time = time.perf_counter()

        pages = []

        with pdfplumber.open(pdf_path) as pdf:

            for page_number, page in enumerate(pdf.pages):

                text = page.extract_text() or ""

                tables = page.extract_tables()

                pages.append(
                    PageResult(
                        page_number=page_number,
                        text=text,
                        tables=tables,
                    )
                )

        elapsed = time.perf_counter() - start_time

        return ExtractionResult(
            document_id=pdf_path.stem,
            extractor=self.name,
            pages=pages,
            processing_time=elapsed,
        )