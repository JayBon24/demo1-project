import argparse
import logging
import sys
from pathlib import Path
from typing import Iterable, List, Optional

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

from app.config import load_config
from app.crawler.simple import SimpleCrawler
from app.parser.simple import SimpleParser
from app.reporting.generator import ReportGenerator
from app.storage.local import LocalStorage
from app.utils.logging import configure_logging


logger = logging.getLogger(__name__)


def handle_init(config_path: str) -> None:
    config = load_config(config_path)
    print("Configured targets:")
    for target in config.targets:
        print(f"- {target.name} ({target.base_url}) rate_limit={target.rate_limit}/s")


def handle_crawl(config_path: str, target_name: Optional[str]) -> None:
    config = load_config(config_path)
    configure_logging()
    targets = _select_targets(config.targets, target_name)
    storage = LocalStorage(config.storage)
    crawler = SimpleCrawler()
    parser = SimpleParser()

    if not targets:
        logger.warning("No targets match '%s'", target_name)
        return

    for target in targets:
        logger.info("Starting crawl (stub) for %s", target.name)
        raw_docs = crawler.fetch(target)
        if not raw_docs:
            logger.info("No documents fetched for %s yet; implement fetching logic.", target.name)
            continue
        storage.save_raw_batch(target, raw_docs)
        parsed_docs = parser.parse_batch(raw_docs)
        storage.save_parsed_batch(target, parsed_docs)
        logger.info("Saved %d parsed documents for %s", len(parsed_docs), target.name)


def handle_report(config_path: str, date: Optional[str]) -> None:
    config = load_config(config_path)
    configure_logging()
    storage = LocalStorage(config.storage)
    docs = list(storage.load_parsed(date=date))
    generator = ReportGenerator(config.report, config.storage.reports_dir)
    report_path = generator.generate_daily(docs, date=date)
    print(f"Report generated: {report_path}")


def _select_targets(targets, name: Optional[str]) -> Iterable:
    if not name:
        return targets
    return [t for t in targets if t.name == name]


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Finance crawler and report CLI")
    parser.add_argument("--config", default="config.example.yml", help="Path to YAML config")
    parser.add_argument("--task", required=True, choices=["init", "crawl", "report"], help="Task to execute")
    parser.add_argument("--target", help="Target name to crawl")
    parser.add_argument("--date", help="Date for report or filtering parsed docs (YYYY-MM-DD)")
    return parser


def main(argv: Optional[List[str]] = None) -> None:
    args = build_arg_parser().parse_args(argv)
    if args.task == "init":
        handle_init(args.config)
    elif args.task == "crawl":
        handle_crawl(args.config, args.target)
    elif args.task == "report":
        handle_report(args.config, args.date)


if __name__ == "__main__":
    main()
