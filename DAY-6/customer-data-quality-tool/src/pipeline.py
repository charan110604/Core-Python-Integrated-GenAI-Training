import argparse
import csv
import sys
from pathlib import Path
from typing import Sequence

from .deduplicator import Deduplicator
from .reporter import close_logger, configure_logger, write_csv, write_report
from .validator import REQUIRED_FIELDS, normalize_record, validate_record


class InputError(ValueError):
    """An input CSV is empty or does not match the expected structure."""


def read_customers(input_csv: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Read UTF-8 CSV data, normalizing headers and rejecting malformed rows."""
    with input_csv.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file, strict=True)
        try:
            raw_headers = next(reader)
        except StopIteration as exc:
            raise InputError("Input file is empty") from exc

        headers = [header.strip().casefold() for header in raw_headers]
        if not all(headers):
            raise InputError("CSV headers must not be empty")
        if len(set(headers)) != len(headers):
            raise InputError("CSV contains duplicate headers after normalization")
        missing = set(REQUIRED_FIELDS) - set(headers)
        if missing:
            raise InputError(f"Missing required CSV columns: {', '.join(sorted(missing))}")
        if "rejection_reason" in headers:
            raise InputError("Input cannot contain the reserved column rejection_reason")

        records = []
        for row in reader:
            if not row:
                continue
            if len(row) != len(headers):
                raise InputError(
                    f"Malformed CSV near line {reader.line_num}: expected "
                    f"{len(headers)} fields, got {len(row)}"
                )
            records.append(normalize_record(dict(zip(headers, row))))
        if not records:
            raise InputError("Input CSV contains no customer records")
        return headers, records


def run_pipeline(input_csv: str | Path, output_dir: str | Path) -> dict[str, int | float]:
    """Process a CSV, write output files, and return the resulting counts.

    Raises OSError, UnicodeError, csv.Error, or InputError if processing fails.
    """
    input_path = Path(input_csv)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    # Never overwrite the source, including with the log opened below.
    for name in ("pipeline.log", "clean_customers.csv", "rejected_customers.csv", "quality_report.txt"):
        if input_path.resolve() == (output_path / name).resolve():
            raise InputError(f"Input file cannot also be an output file: {input_path}")

    logger = configure_logger(output_path)
    try:
        logger.info("Starting pipeline for %s", input_path)
        headers, records = read_customers(input_path)
        tracker = Deduplicator()
        clean: list[dict[str, str]] = []
        rejected: list[dict[str, str]] = []
        duplicate_count = 0
        for record in records:
            reasons = validate_record(record)
            if not reasons:
                reasons = tracker.check_and_add(record)
                if reasons:
                    duplicate_count += 1
            if reasons:
                rejected.append({**record, "rejection_reason": ";".join(reasons)})
            else:
                clean.append(record)

        write_csv(output_path / "clean_customers.csv", headers, clean)
        write_csv(output_path / "rejected_customers.csv", [*headers, "rejection_reason"], rejected)
        report = write_report(output_path, len(records), clean, rejected, duplicate_count)
        logger.info(
            "Completed: total=%d clean=%d rejected=%d duplicates=%d",
            len(records), len(clean), len(rejected), duplicate_count,
        )
        print(report, end="")
        return {
            "total": len(records),
            "valid": len(clean),
            "rejected": len(rejected),
            "duplicates": duplicate_count,
            "pass_rate": 100 * len(clean) / len(records),
        }
    except (OSError, UnicodeError, csv.Error, InputError):
        logger.exception("Pipeline failed for %s", input_path)
        raise
    finally:
        close_logger(logger)


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line interface, returning a process exit code."""
    parser = argparse.ArgumentParser(description="Validate and deduplicate customer data.")
    parser.add_argument("--input", required=True, help="Input UTF-8 customer CSV")
    parser.add_argument("--output", required=True, help="Output directory")
    args = parser.parse_args(argv)
    try:
        run_pipeline(args.input, args.output)
    except (OSError, UnicodeError, csv.Error, InputError) as exc:
        print(f"Pipeline failed: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
