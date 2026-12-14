"""Identify duplicates among previously accepted customer records."""

import re
from typing import Mapping


class Deduplicator:
    def __init__(self) -> None:
        """Create an empty duplicate tracker."""
        self._ids: set[str] = set()
        self._emails: set[str] = set()
        self._phones: set[str] = set()

    def check_and_add(self, record: Mapping[str, str]) -> list[str]:
        """Return duplicate reasons, or remember a record if it is unique.

        Call only for records that have passed validation. A rejected duplicate
        does not reserve any of its otherwise unique keys.
        """
        customer_id = record["customer_id"].strip().casefold()
        email = record["email"].strip().casefold()
        phone = re.sub(r"[^0-9]", "", record["phone"])
        reasons = []
        if customer_id in self._ids:
            reasons.append("duplicate_customer_id")
        if email in self._emails:
            reasons.append("duplicate_email")
        if phone in self._phones:
            reasons.append("duplicate_phone")
        if not reasons:
            self._ids.add(customer_id)
            self._emails.add(email)
            self._phones.add(phone)
        return reasons
