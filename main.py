"""Write the two-line image prompt entry to /output/entry.txt."""

from pathlib import Path

PROMPT = (
    "[subject], as found not posed, eye-level, soft window light, "
    "plain wall behind, one scuff on its nearest edge"
)


DETAIL = "one scuff on its nearest edge"


def entry_text() -> str:
    return PROMPT + "\n" + DETAIL


def main() -> None:
    text = entry_text()
    assert len(text) <= 140
    assert len(text.splitlines()) == 2
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
