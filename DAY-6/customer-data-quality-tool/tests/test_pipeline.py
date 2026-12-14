import contextlib
import csv
import io
import tempfile
import unittest
from pathlib import Path

from src.pipeline import InputError, main, run_pipeline

HEADERS = " Customer_ID , NAME , Email , Phone , City , Date_of_Registration , Note \n"
VALID = " A01 , Alice , Alice@example.com , 2025550101 , Boston , 2024-02-29 , first \n"


class PipelineTests(unittest.TestCase):
    
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "input.csv"
        self.output = self.root / "output"

    def test_outputs_and_counts(self) -> None:
        self.source.write_text(
            "\ufeff" + HEADERS + VALID
            + "A02,Bob,bad,2025550102,Boston,2024-01-01,invalid\n"
            + "a01,Carol,carol@example.com,2025550103,Denver,2024-01-01,duplicate\n"
            + "A03,Dan,bad,2025550104,Miami,2026-02-30,multiple\n"
            + "A04,Eve,good@example.com,2025550105,Miami,2024-01-01,clean\n",
            encoding="utf-8",
        )
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout):
            summary = run_pipeline(self.source, self.output)
        self.assertEqual(summary, {"total": 5, "valid": 2, "rejected": 3, "duplicates": 1, "pass_rate": 40.0})

        with (self.output / "clean_customers.csv").open(encoding="utf-8", newline="") as file:
            clean = list(csv.DictReader(file))
        with (self.output / "rejected_customers.csv").open(encoding="utf-8", newline="") as file:
            rejected = list(csv.DictReader(file))
        self.assertEqual([row["customer_id"] for row in clean], ["A01", "A04"])
        self.assertEqual(clean[0]["note"], "first")
        self.assertEqual(
            [row["rejection_reason"] for row in rejected],
            ["invalid_email_format", "duplicate_customer_id", "invalid_email_format;invalid_date"],
        )
        report = (self.output / "quality_report.txt").read_text(encoding="utf-8")
        for expected in (
            "Total records read: 5", "Total valid/clean records: 2",
            "Total rejected records: 3", "invalid_email_format: 2",
            "invalid_date: 1", "duplicate_customer_id: 1",
            "Duplicate records detected: 1", "Overall data quality pass rate: 40.00%",
        ):
            self.assertIn(expected, report)
        self.assertEqual(stdout.getvalue(), report)
        self.assertIn("Completed: total=5 clean=2 rejected=3 duplicates=1",
                      (self.output / "pipeline.log").read_text(encoding="utf-8"))

    def test_invalid_record_does_not_reserve_keys(self) -> None:
        self.source.write_text(
            HEADERS
            + "A01,Alice,bad,2025550101,Boston,2024-01-01,invalid\n"
            + VALID,
            encoding="utf-8",
        )
        with contextlib.redirect_stdout(io.StringIO()):
            summary = run_pipeline(self.source, self.output)
        self.assertEqual((summary["valid"], summary["duplicates"]), (1, 0))

    def test_bad_inputs_are_reported_and_logged(self) -> None:
        cases = [
            (b"", InputError),
            (HEADERS.encode(), InputError),
            (b"id,name\n1,Alice\n", InputError),
            ((HEADERS + "A01,Alice\n").encode(), InputError),
            ((HEADERS + '"unclosed\n').encode(), csv.Error),
            (b"\xff\xfe", UnicodeDecodeError),
        ]
        for content, error in cases:
            with self.subTest(content=content):
                self.source.write_bytes(content)
                with self.assertRaises(error):
                    run_pipeline(self.source, self.output)
                self.assertIn("Pipeline failed", (self.output / "pipeline.log").read_text(encoding="utf-8"))

    def test_missing_input_and_cli_failure(self) -> None:
        stderr = io.StringIO()
        with contextlib.redirect_stderr(stderr):
            result = main(["--input", str(self.source), "--output", str(self.output)])
        self.assertEqual(result, 1)
        self.assertIn("Pipeline failed:", stderr.getvalue())
        self.assertIn("FileNotFoundError", (self.output / "pipeline.log").read_text(encoding="utf-8"))

    def test_normalized_duplicate_headers_and_reserved_column(self) -> None:
        for header in (HEADERS.rstrip() + ",name\n", HEADERS.rstrip() + ",rejection_reason\n"):
            with self.subTest(header=header):
                self.source.write_text(header + VALID, encoding="utf-8")
                with self.assertRaises(InputError):
                    run_pipeline(self.source, self.output)

    def test_input_cannot_be_overwritten_by_output(self) -> None:
        self.output.mkdir()
        source = self.output / "pipeline.log"
        source.write_text("original", encoding="utf-8")
        with self.assertRaises(InputError):
            run_pipeline(source, self.output)
        self.assertEqual(source.read_text(encoding="utf-8"), "original")


if __name__ == "__main__":
    unittest.main()
