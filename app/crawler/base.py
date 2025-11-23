from abc import ABC, abstractmethod
from typing import List

from app.models import RawDocument, TargetConfig


class BaseCrawler(ABC):
    @abstractmethod
    def fetch(self, target: TargetConfig) -> List[RawDocument]:
        # Fetch raw documents for a target.
        raise NotImplementedError
