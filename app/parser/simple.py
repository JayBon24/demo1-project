import logging
from typing import Iterable, List

from app.models import ParsedDocument, RawDocument
from app.parser.base import BaseParser

logger = logging.getLogger(__name__)


class SimpleParser(BaseParser):
    def parse_batch(self, raw_docs: Iterable[RawDocument]) -> List[ParsedDocument]:
        parsed: List[ParsedDocument] = []
        for doc in raw_docs:
            parsed.append(
                ParsedDocument(
                    target=doc.target,
                    url=doc.url,
                    title=doc.meta.get("title"),
                    published_at=None,
                    content=doc.content or "",
                    tags=doc.meta.get("tags", []),
                    numbers={},
                    meta=doc.meta,
                )
            )
        if not parsed:
            logger.info("Parser received no documents; returning empty list.")
        return parsed
