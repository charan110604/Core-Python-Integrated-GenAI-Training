import unittest
from src.validator import REQUIRED_FIELDS, normalize_record, validate_record

class ValidatorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.record = {
            "customer_id": "C01",
            "name": "Alice",
            "email": "alice@example.com",
            "phone": "+1 (202) 555-0101",
            "city": "Boston",
            "date_of_registration": "2024-02-29",
        }

    def test_valid_record_and_trimming(self) -> None:
        record = {key: f" {value} " for key, value in self.record.items()}
        self.assertEqual(normalize_record(record), self.record)
        self.assertEqual(validate_record(record), [])

    def test_each_required_field(self) -> None:
        for field in REQUIRED_FIELDS:
            with self.subTest(field=field):
                record = {**self.record, field: "  "}
                self.assertEqual(validate_record(record), [f"missing_{field}"])

    def test_invalid_emails(self) -> None:
        for email in ("alice.example.com", "alice@domain", "a..b@example.com", "@example.com"):
            with self.subTest(email=email):
                self.assertIn("invalid_email_format", validate_record({**self.record, "email": email}))

    def test_phone_formats(self) -> None:
        for phone in ("2025550101", "(202) 555-0101", "+44 20 7946 0958"):
            with self.subTest(phone=phone):
                self.assertEqual(validate_record({**self.record, "phone": phone}), [])
        for phone in ("12345", "202-555-ABCD", "202)555(0101", "++12025550101", "1234567890123456"):
            with self.subTest(phone=phone):
                self.assertIn("invalid_phone_format", validate_record({**self.record, "phone": phone}))

    def test_invalid_dates(self) -> None:
        for date in ("2026-02-30", "2023-02-29", "2024-2-01", "not-a-date"):
            with self.subTest(date=date):
                self.assertIn("invalid_date", validate_record({**self.record, "date_of_registration": date}))

    def test_multiple_failures_are_reported(self) -> None:
        record = {**self.record, "email": "bad", "phone": "1", "city": ""}
        self.assertEqual(
            validate_record(record),
            ["missing_city", "invalid_email_format", "invalid_phone_format"],
        )


if __name__ == "__main__":
    unittest.main()
