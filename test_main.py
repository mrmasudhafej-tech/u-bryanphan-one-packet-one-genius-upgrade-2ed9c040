"""Gate tests: one English sentence, 1-180 chars, naming the upgrade."""

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from main import ENTRY, MAX_CHARS, validate


def test_within_char_gate():
    assert 1 <= len(ENTRY) <= MAX_CHARS == 180
    assert ENTRY.strip()


def test_exactly_one_sentence_single_line():
    assert "\n" not in ENTRY
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1
    assert "!" not in ENTRY and "?" not in ENTRY


def test_names_single_practical_upgrade_with_sensory_detail():
    lowered = ENTRY.lower()
    for word in ("egg yolk", "kewpie", "garlic", "broth"):
        assert word in lowered
    for word in ("silky", "golden", "tonkotsu-rich", "glossily"):
        assert word in lowered


def test_validate_accepts_entry_and_rejects_overlong():
    assert validate(ENTRY) == ENTRY
    try:
        validate("x" * 181 + ".")
    except ValueError:
        pass
    else:
        raise AssertionError("overlong entry should be rejected")


def test_program_writes_entry_file():
    here = Path(__file__).resolve().parent
    result = subprocess.run(
        [sys.executable, "-P", "-s", str(here / "main.py")],
        capture_output=True,
        text=True,
        check=True,
    )
    assert result.stdout.strip() == ENTRY
    written = Path("/output/entry.txt")
    if not written.exists():
        written = here / "output" / "entry.txt"
    text = written.read_text(encoding="utf-8")
    assert text == ENTRY
    assert len(text) <= 180


if __name__ == "__main__":
    test_within_char_gate()
    test_exactly_one_sentence_single_line()
    test_names_single_practical_upgrade_with_sensory_detail()
    test_validate_accepts_entry_and_rejects_overlong()
    test_program_writes_entry_file()
    print(f"all tests passed; entry is {len(ENTRY)} chars")
