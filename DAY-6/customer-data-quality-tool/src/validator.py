import re
from datetime import datetime
from typing import Mapping

REQUIRED_FIELDS = (
    "customer_id",
    "name",
    "email",
    "phone",
    "city",
    "date_of_registration",
)

# Require a non-empty local part, domain labels, and a final alphabetic TLD.
# This deliberately checks a practical subset rather than every RFC mailbox.
EMAIL_PATTERN = re.compile(
    r"[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*@"
    r"[A-Za-z0-9]+(?:[A-Za-z0-9-]*[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9]+(?:[A-Za-z0-9-]*[A-Za-z0-9])?)*"
    r"\.[A-Za-z]{2,}"
)
PHONE_PATTERN = re.compile(r"\+?(?:[0-9]+|\([0-9]+\))(?:[ -]?(?:[0-9]+|\([0-9]+\)))*")
DATE_PATTERN = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def normalize_record(record: Mapping[str, str]) -> dict[str, str]:
    """Strip surrounding whitespace from a record's field values."""
    return {key: value.strip() for key, value in record.items()}


def validate_record(record: Mapping[str, str]) -> list[str]:
    """Return all applicable validation reasons for a customer record."""
    values = {field: record.get(field, "").strip() for field in REQUIRED_FIELDS}
    reasons = [f"missing_{field}" for field, value in values.items() if not value]

    email = values["email"]
    if email and not EMAIL_PATTERN.fullmatch(email):
        reasons.append("invalid_email_format")

    phone = values["phone"]
    digits = re.sub(r"[^0-9]", "", phone)
    if phone and (not PHONE_PATTERN.fullmatch(phone) or not 10 <= len(digits) <= 15):
        reasons.append("invalid_phone_format")

    date = values["date_of_registration"]
    if date:
        try:
            if not DATE_PATTERN.fullmatch(date):
                raise ValueError("Date must use YYYY-MM-DD")
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            reasons.append("invalid_date")
    return reasons
