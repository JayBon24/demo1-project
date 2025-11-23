import logging
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Iterable, List, Optional

from app.models import ParsedDocument, ReportConfig

logger = logging.getLogger(__name__)


class ReportGenerator:
    def __init__(self, config: ReportConfig, reports_dir: str) -> None:
        self.config = config
        self.reports_dir = Path(reports_dir)
        self.reports_dir.mkdir(parents=True, exist_ok=True)

    def generate_daily(self, documents: Iterable[ParsedDocument], date: Optional[str] = None) -> Path:
        doc_list: List[ParsedDocument] = list(documents)
        if date:
            report_date = date
        else:
            report_date = datetime.utcnow().date().isoformat()

        lines: List[str] = [f"# Finance Crawl Report ({report_date})", "", f"Timezone: {self.config.timezone}", ""]
        grouped = defaultdict(list)
        for doc in doc_list:
            grouped[doc.target].append(doc)

        if not doc_list:
            lines.append("No documents available. Implement crawling and parsing to populate data.")
        else:
            for target, items in grouped.items():
                lines.append(f"## {target}")
                for item in items:
                    title = item.title or item.url
                    published = item.published_at.isoformat() if item.published_at else "unknown"
                    lines.append(f"- **{title}** (published: {published})")
                lines.append("")

        output_path = self.reports_dir / f"report_{report_date}.md"
        output_path.write_text("
".join(lines), encoding="utf-8")
        logger.info("Report saved to %s", output_path)
        return output_path
