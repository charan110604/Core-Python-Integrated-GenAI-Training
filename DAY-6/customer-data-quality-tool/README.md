# Customer Data Quality & Validation Automation Tool

A standard-library-only Python tool that validates customer CSV data, rejects
duplicates, and writes a quality report. Python 3.10 or later is required.

## Setup and run

Open a terminal in the `customer-data-quality-tool` folder. No packages need to
be installed. Optionally create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Run the sample:

```text
python -m src.pipeline --input data/sample_customers.csv --output output
```

On Windows, backslashes can also be used in those paths. Supply your own CSV
and output directory with the same options. The output directory is created if
necessary. The CSV and report files are replaced on each successful run; the
log is appended to. The input must not be one  of the output files.

## Input and rules

The CSV must be UTF-8 (a UTF-8 BOM is accepted) and have these headers:
`customer_id`, `name`, `email`, `phone`, `city`, and
`date_of_registration`. Header case and surrounding whitespace are normalized;
cell values are stripped but otherwise retain their original case. Additional
columns are preserved, but `rejection_reason` is reserved for output. Missing,
empty, or duplicated headers, inconsistent row widths, malformed CSV, invalid
encoding, an empty file, and a header-only file cause a clear error and a
nonzero CLI exit. Blank lines are ignored.

All six fields are required. Emails use a practical format check rather than
the full email RFC. Phone numbers must contain 10–15 digits, with an optional
leading `+` and spaces, hyphens, or parentheses around digit groups. Dates
must use `YYYY-MM-DD` and be real calendar dates.

Only records that pass validation are checked for duplicates. Customer IDs and
emails are matched without regard to case or surrounding whitespace; phone
numbers are matched by digits, ignoring formatting and the leading `+`.
Country codes are **not** inferred: `2025550101` and `12025550101` are
different numbers. The first accepted record wins. Invalid records and
rejected duplicates do not reserve keys.

## Outputs

- `output/clean_customers.csv`: accepted, trimmed records.
- `output/rejected_customers.csv`: rejected records and semicolon-separated
  `rejection_reason` values.
- `output/quality_report.txt`: record counts, counts by reason, duplicate
  record count, and pass rate; also printed to stdout.
- `output/pipeline.log`: timestamped run messages and errors, including
  exception details where logging could be initialized.

A record can have multiple rejection reasons, so reason counts may exceed the
number of rejected records. Duplicate counts are per rejected record, not per
matching key. Input errors are also printed to stderr; errors creating the
output directory or log may occur before logging can be initialized. A failed
run may leave outputs from an earlier run; check the exit code.

## Tests

Run from the project folder:

```text
python -m unittest discover -s tests
```

## Two-person team division

1. **SRI SAI:** Own validation and duplicate detection, their unit tests,
   and demonstration of input rules.
2. **CHARAN:** Own the pipeline, reporting, end-to-end tests, and CLI demo.

Review the CSV contract and reason codes together before integration.
