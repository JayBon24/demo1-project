import logging
from pathlib import Path
from typing import Dict, List

import yaml

from app.models import ProjectConfig, ReportConfig, StorageConfig, TargetConfig

logger = logging.getLogger(__name__)


def load_config(path: str) -> ProjectConfig:
    config_path = Path(path)
    if not config_path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    raw_data = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    targets_data: List[Dict] = raw_data.get("targets", [])

    targets = [
        TargetConfig(
            name=item["name"],
            base_url=item["base_url"],
            list_path=item.get("list_path", "/"),
            rate_limit=float(item.get("rate_limit", 1.0)),
            user_agent=item.get("user_agent"),
        )
        for item in targets_data
    ]

    storage_data = raw_data.get("storage", {})
    storage = StorageConfig(
        raw_dir=storage_data.get("raw_dir", "data/raw"),
        parsed_dir=storage_data.get("parsed_dir", "data/parsed"),
        reports_dir=storage_data.get("reports_dir", "data/reports"),
    )

    report_data = raw_data.get("report", {})
    report = ReportConfig(timezone=report_data.get("timezone", "UTC"))

    if not targets:
        logger.warning("No targets defined in config.")

    return ProjectConfig(targets=targets, storage=storage, report=report)
