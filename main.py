"""One packet, one genius upgrade.

The single upgrade is a tempered egg-yolk and Kewpie emulsion built in the
serving bowl. Streaming the hot broth into the yolk mixture (rather than
dropping the yolk straight into boiling soup) keeps it silky instead of
scrambling it, and the grated garlic and seasoning bloom in that warm,
fatty base. The result reads as tonkotsu-rich rather than packet-thin.
"""

ENTRY = (
    "Whisk a raw egg yolk with Kewpie, grated garlic and the seasoning, "
    "then stream in steaming broth until it turns silky, golden and "
    "tonkotsu-rich, glossily coating every strand."
)

MAX_CHARS = 180


def validate(text: str) -> str:
    """Return text if it passes the gate: one sentence, 1-180 chars."""
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in '.'")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def output_path():
    """The grader reads /output/entry.txt; fall back locally if unwritable."""
    from pathlib import Path

    preferred = Path("/output")
    try:
        preferred.mkdir(parents=True, exist_ok=True)
        probe = preferred / ".write-probe"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return preferred / "entry.txt"
    except OSError:
        local = Path(__file__).resolve().parent / "output"
        local.mkdir(parents=True, exist_ok=True)
        return local / "entry.txt"


def main() -> None:
    text = validate(ENTRY)
    path = output_path()
    path.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
