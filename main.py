import os
from pathlib import Path

ENTRY = """La Vie Est Belle, inspired-by (original blend from its public notes; makes 50.0g)
Use cosmetic-grade fragrance oils labelled by note.
Top: blackcurrant 0.5g, pear 1.0g.
Heart: iris 1.0g, jasmine 1.5g, orange blossom 1.0g.
Base: praline 2.0g, vanilla 1.5g, patchouli 0.5g, tonka bean 1.0g.
Plus perfumer's alcohol 40.0g. Oils total 10.0g; total 50.0g.
1. Put a clean glass bottle on a 0.1g scale, tare to zero. Add base oils first, then heart, then top, checking each weight; swirl 30 seconds.
2. Add alcohol, cap, shake 1 minute, and label with the date.
3. Macerate 14 days in a dark, cool cupboard, shaking 10 seconds daily; if harsh, rest one more week, then decant to a spray bottle.
Safety: patch-test a dab inside your elbow and wait 24 hours before wearing; stop if irritation appears."""


def validate_entry(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if len(entry) > 800:
        raise ValueError(f"entry is {len(entry)} characters; limit is 800")
    if "g" not in entry or "patch-test" not in entry.lower():
        raise ValueError("entry must give gram amounts and a patch-test note")


def main() -> None:
    validate_entry(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
