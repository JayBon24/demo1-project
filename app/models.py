from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional


@dataclass
class TargetConfig:
    name: str
    base_url: str
    list_path: str
    rate_limit: float = 1.0
    user_agent: Optional[str] = None


@dataclass
class StorageConfig:
    raw_dir: str = "data/raw"
    parsed_dir: str = "data/parsed"
    reports_dir: str = "data/reports"


@dataclass
class ReportConfig:
    timezone: str = "UTC"


@dataclass
class RawDocument:
    target: str
    url: str
    retrieved_at: datetime
    content: str
    meta: Dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> Dict:
        return {
            "target": self.target,
            "url": self.url,
            "retrieved_at": self.retrieved_at.isoformat(),
            "content": self.content,
            "meta": self.meta,
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "RawDocument":
        return cls(
            target=data["target"],
            url=data["url"],
            retrieved_at=datetime.fromisoformat(data["retrieved_at"]),
            content=data["content"],
            meta=data.get("meta", {}),
        )


@dataclass
class ParsedDocument:
    target: str
    url: str
    title: Optional[str]
    published_at: Optional[datetime]
    content: str
    tags: List[str] = field(default_factory=list)
    numbers: Dict[str, float] = field(default_factory=dict)
    meta: Dict[str, str] = field(default_factory=dict)

    def to_dict(self) -> Dict:
        return {
            "target": self.target,
            "url": self.url,
            "title": self.title,
            "published_at": self.published_at.isoformat() if self.published_at else None,
            "content": self.content,
            "tags": self.tags,
            "numbers": self.numbers,
            "meta": self.meta,
        }

    @classmethod
    def from_dict(cls, data: Dict) -> "ParsedDocument":
        published = data.get("published_at")
        published_at = datetime.fromisoformat(published) if published else None
        return cls(
            target=data["target"],
            url=data["url"],
            title=data.get("title"),
            published_at=published_at,
            content=data.get("content", ""),
            tags=data.get("tags", []),
            numbers=data.get("numbers", {}),
            meta=data.get("meta", {}),
        )


@dataclass
class ProjectConfig:
    targets: List[TargetConfig]
    storage: StorageConfig
    report: ReportConfig
