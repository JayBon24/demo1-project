from abc import ABC, abstractmethod
from typing import Iterable, List

from app.models import ParsedDocument, RawDocument


class BaseParser(ABC):
    @abstractmethod
    def parse_batch(self, raw_docs: Iterable[RawDocument]) -> List[ParsedDocument]:
        raise NotImplementedError
