import unittest
from src.deduplicator import Deduplicator

class DeduplicatorTests(unittest.TestCase):

    def setUp(self) -> None:
        self.tracker = Deduplicator()
        self.first = {"customer_id": "C01", "email": "Alice@example.com", "phone": "+1 (202) 555-0101"}
        self.assertEqual(self.tracker.check_and_add(self.first), [])

    def test_exact_duplicate_reports_all_matching_keys(self) -> None:
        self.assertEqual(
            self.tracker.check_and_add(self.first),
            ["duplicate_customer_id", "duplicate_email", "duplicate_phone"],
        )

    def test_case_and_whitespace_normalized_id(self) -> None:
        row = {"customer_id": " c01 ", "email": "other@example.com", "phone": "2025550199"}
        self.assertEqual(self.tracker.check_and_add(row), ["duplicate_customer_id"])

    def test_case_and_whitespace_normalized_email(self) -> None:
        row = {"customer_id": "C02", "email": " ALICE@EXAMPLE.COM ", "phone": "2025550199"}
        self.assertEqual(self.tracker.check_and_add(row), ["duplicate_email"])

    def test_normalized_phone(self) -> None:
        row = {"customer_id": "C02", "email": "other@example.com", "phone": "1-202-555-0101"}
        self.assertEqual(self.tracker.check_and_add(row), ["duplicate_phone"])

    def test_rejected_record_does_not_reserve_other_keys(self) -> None:
        duplicate = {"customer_id": "C01", "email": "other@example.com", "phone": "2025550199"}
        self.assertEqual(self.tracker.check_and_add(duplicate), ["duplicate_customer_id"])
        unique = {**duplicate, "customer_id": "C02"}
        self.assertEqual(self.tracker.check_and_add(unique), [])


if __name__ == "__main__":
    unittest.main()
