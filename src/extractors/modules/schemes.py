from dataclasses import dataclass, field


@dataclass
class PageResult:
    page_number: int
    text: str = ""
    tables: list = field(default_factory=list)


@dataclass
class ExtractionResult:
    document_id: str
    extractor: str
    pages: list[PageResult] = field(default_factory=list)
    processing_time: float = 0.0

    @property
    def full_text(self) -> str:
        return "\n".join(
            page.text
            for page in self.pages
        )