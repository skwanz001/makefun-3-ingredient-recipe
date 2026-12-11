"""Write the one-line recipe entry to /output/entry.txt."""

from pathlib import Path

ENTRY = (
    "Press cheap button mushrooms in a dry hot pan under a heavy pot "
    "for 6 minutes till they squeak, then glaze with butter and soy: "
    "seared steak tips, not sponges."
)

assert 1 <= len(ENTRY) <= 160


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
