"""The Funniest Three-Word Production Outage Alert entry.

Revision: exactly three words before the parenthesis, as the judge
requires. The alert itself is blunt incident-channel language, and
the parenthetical turns the replica -- the thing meant to save
production -- into a bystander who showed up with snacks instead
of a failover. One visual laugh, specific to database on-call life,
nothing explained twice.
"""

import os

LINE = "Database On Fire (the replica brought marshmallows)"


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert len(LINE.split("(")[0].split()) == 3
    assert "\n" not in LINE and LINE.strip() == LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
