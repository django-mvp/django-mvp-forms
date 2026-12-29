"""The decision records are numbered once each."""

import re
from collections import Counter
from pathlib import Path

RECORDS = Path(__file__).parents[2] / "docs" / "adr"
NUMBERED = re.compile(r"(\d{4})-.+\.md")


class TestDecisionRecords:
    def test_no_two_records_share_a_number(self):
        numbers = Counter(
            found.group(1)
            for path in RECORDS.glob("*.md")
            if (found := NUMBERED.fullmatch(path.name))
        )

        assert [number for number, count in numbers.items() if count > 1] == []

    def test_each_record_names_its_own_number_in_its_title(self):
        wrong = [
            path.name
            for path in RECORDS.glob("*.md")
            if (found := NUMBERED.fullmatch(path.name))
            and not path.read_text().startswith(f"# ADR {found.group(1)} ")
        ]

        assert wrong == []
