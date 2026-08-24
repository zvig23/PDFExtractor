import time
from pathlib import Path

from docling.document_converter import DocumentConverter

from src.extractors.BaseExtractor import BaseExtractor
from src.extractors.modules.schemes import ExtractionResult, PageResult



class DoclingExtractor(BaseExtractor):

    name = "docling"

    def supports_tables(self) -> bool:
        return True

    def supports_ocr(self) -> bool:
        return True

    def __init__(self):
        self.converter = DocumentConverter()

    def extract(self, pdf_path: Path) -> ExtractionResult:

        start_time = time.perf_counter()

        result = self.converter.convert(str(pdf_path))

        document = result.document

        # Simplest representation for the benchmark
        text = document.export_to_markdown()

        elapsed = time.perf_counter() - start_time

        return ExtractionResult(
            document_id=pdf_path.stem,
            extractor=self.name,
            pages=[
                PageResult(
                    page_number=0,
                    text=text,
                )
            ],
            processing_time=elapsed,
        )