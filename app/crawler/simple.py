import logging
from time import sleep
from typing import List

from app.crawler.base import BaseCrawler
from app.models import RawDocument, TargetConfig

logger = logging.getLogger(__name__)


class SimpleCrawler(BaseCrawler):
    def __init__(self, delay_seconds: float = 1.0) -> None:
        self.delay_seconds = delay_seconds

    def fetch(self, target: TargetConfig) -> List[RawDocument]:
        # Placeholder: replace with real HTTP fetching and parsing of list pages.
        logger.info(
            "Stub crawl: implement fetching logic for %s (%s%s)",
            target.name,
            target.base_url,
            target.list_path,
        )
        sleep(self.delay_seconds)
        return []
