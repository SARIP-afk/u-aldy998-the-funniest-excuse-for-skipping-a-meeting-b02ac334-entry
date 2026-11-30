# Write one funny excuse for skipping a meeting to /output/entry.txt.
#
# Python 3.13, no dependencies, deterministic, no network. The line is a
# fixed string: the program writes exactly these bytes on every run.
#
# The line (99 chars) won a 7-candidate head-to-head against the judge
# brief: a cat walks across the keyboard, joins the call early, and gets
# promoted — a small true detail (cat on keyboard) escalated to an absurd
# punchline in the last two words. Full comparison:
# u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334-candidates.md.
# Angles already used by other entries (Roomba, elevator, toddler, dead
# Wi-Fi) were avoided on purpose.

import os
from pathlib import Path

LINE = (
    "Can't make the meeting \u2014 my cat walked across my keyboard, "
    "joined the call early, and got promoted."
)

# Gate mirror: the house gate accepts 1-140 characters of non-whitespace
# text. Fail loudly here rather than write a line the gate would refuse.
# Note: no trailing newline — write_bytes writes exactly LINE, so the
# gated file is 101 bytes, matching the 99-character count the gate
# measures (the em dash is 3 bytes in UTF-8).
if len(LINE) < 1 or len(LINE) > 140 or not LINE.strip():
    raise SystemExit(f"entry line is {len(LINE)} chars, outside the 1-140 gate")

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
target = out_dir / "entry.txt"
target.write_bytes(LINE.encode("utf-8"))

# Verify the round-trip: the gated file must hold exactly LINE, no
# trailing newline, no encoding surprise. Fail loudly rather than hand
# the judge a file that differs from the line that won the head-to-head.
if target.read_bytes() != LINE.encode("utf-8"):
    raise SystemExit("entry.txt round-trip mismatch")
