import csv
import logging
from collections import Counter
from pathlib import Path
from typing import Mapping, Sequence


def configure_logger(output_dir: Path) -> logging.Logger:
    logger = logging.Logger("customer_data_quality", level=logging.INFO)
    handler = logging.FileHandler(output_dir / "pipeline.log", encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    return logger


def close_logger(logger: logging.Logger) -> None:
    for handler in logger.handlers[:]:
        handler.close()
        logger.removeHandler(handler)


def write_csv(path: Path, fields: Sequence[str], records: Sequence[Mapping[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(records)


def write_report(
    output_dir: Path,
    total: int,
    clean: Sequence[Mapping[str, str]],
    rejected: Sequence[Mapping[str, str]],
    duplicate_count: int,
) -> str:
    counts = Counter(
        reason
        for record in rejected
        for reason in record["rejection_reason"].split(";")
    )
    rate = 100 * len(clean) / total if total else 0.0
    lines = [
        "Customer Data Quality Report",
        f"Total records read: {total}",
        f"Total valid/clean records: {len(clean)}",
        f"Total rejected records: {len(rejected)}",
        "Rejected records by reason:",
    ]
    lines.extend(f"  {reason}: {count}" for reason, count in sorted(counts.items()))
    if not counts:
        lines.append("  None")
    lines.extend(
        [
            f"Duplicate records detected: {duplicate_count}",
            f"Overall data quality pass rate: {rate:.2f}%",
        ]
    )
    report = "\n".join(lines) + "\n"
    (output_dir / "quality_report.txt").write_text(report, encoding="utf-8")
    return report
