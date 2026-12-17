"""The Funniest Three-Word Production Outage Alert entry.

Exactly three words before the parenthesis, as the judge requires.
The alert escalates like a real incident, then the parenthetical
lands the twist: the channel is so full of panicking humans that
even the automated alert bot has quietly left the chat. Specific
to on-call life, one clean laugh, nothing explained twice.
"""

import os

LINE = "Incident Channel Full (even the alert bot left)"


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
