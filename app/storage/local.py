import json
import logging
import re
from datetime import datetime
from pathlib import Path
from typing import Iterable, List, Optional

from app.models import ParsedDocument, RawDocument, StorageConfig, TargetConfig

logger = logging.getLogger(__name__)


class LocalStorage:
    def __init__(self, config: StorageConfig) -> None:
        self.raw_dir = Path(config.raw_dir)
        self.parsed_dir = Path(config.parsed_dir)
        self.reports_dir = Path(config.reports_dir)
        for p in [self.raw_dir, self.parsed_dir, self.reports_dir]:
            p.mkdir(parents=True, exist_ok=True)

    def save_raw_batch(self, target: TargetConfig, docs: Iterable[RawDocument]) -> List[Path]:
        saved: List[Path] = []
        target_dir = self.raw_dir / target.name
        target_dir.mkdir(parents=True, exist_ok=True)
        for doc in docs:
            slug = self._slugify(doc.url)
            filename = f"{doc.retrieved_at:%Y%m%dT%H%M%S}_{slug}.html"
            path = target_dir / filename
            path.write_text(doc.content, encoding="utf-8")
            saved.append(path)
            logger.debug("Saved raw HTML to %s", path)
        return saved

    def save_parsed_batch(self, target: TargetConfig, docs: Iterable[ParsedDocument]) -> List[Path]:
        saved: List[Path] = []
        target_dir = self.parsed_dir / target.name
        target_dir.mkdir(parents=True, exist_ok=True)
        for doc in docs:
            slug = self._slugify(doc.url)
            filename = f"{doc.published_at:%Y%m%d}" if doc.published_at else f"{datetime.utcnow():%Y%m%d}"
            filename = f"{filename}_{slug}.json"
            path = target_dir / filename
            path.write_text(json.dumps(doc.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
            saved.append(path)
            logger.debug("Saved parsed JSON to %s", path)
        return saved

    def load_parsed(self, date: Optional[str] = None) -> Iterable[ParsedDocument]:
        if not self.parsed_dir.exists():
            return []
        pattern = f"{date.replace('-', '')}_*.json" if date else "*.json"
        for path in self.parsed_dir.rglob(pattern):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                yield ParsedDocument.from_dict(data)
            except Exception as exc:  # noqa: BLE001
                logger.warning("Failed to load parsed file %s: %s", path, exc)

    def _slugify(self, text: str) -> str:
        text = re.sub(r"[^A-Za-z0-9_-]", "-", text)
        text = re.sub(r"-+", "-", text).strip("-")
        return text[:50] or "item"
