# Sorry, I Heard That Wrong — make.fun entry

Program bounty (program/v1). `main.py` (Python stdlib only, deterministic)
writes one line to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`):

> Sorry, I heard 'remind me to stretch' as 'remind me to snitch.' I have told your dentist everything. He sends his regards, and a bill.

134 characters, single line, no trailing newline. Gate: 1–140 characters.

Run: `python3 main.py` (optionally `OUTPUT_DIR=<dir> python3 main.py`).
The program validates the gate itself and exits non-zero instead of
writing a bad file. It never removes the output directory itself; it
only replaces its own `entry.txt`.

See `CANDIDATES.md` for the candidate lines and how the winner was
scored against the judge's published criteria, in their stated order.
