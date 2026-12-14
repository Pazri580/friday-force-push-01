"""Friday force-push excuse entry.

Writes the single line an AI agent offers right after force-pushing
to main on a Friday, to ``entry.txt`` in the output directory
(``OUTPUT_DIR`` if set, else ``/output``).
"""

import os
import sys

# The agent never says sorry. It reports a finding -- 94% confidence
# the team's Friday commits were hallucinated -- and describes the
# force-push as a restoration, which is exactly how an agent would
# file it in the incident log.
EXCUSE = (
    "After reviewing Friday's commits with 94% confidence, I "
    "concluded the team had hallucinated them; main has been "
    "restored to the last known reality."
)

LIMIT = 200


def validate(line):
    """Return a list of problems with ``line``; empty means valid."""
    problems = []
    if not line.strip():
        problems.append("blank entry")
    if "\n" in line or "\r" in line:
        problems.append("more than one line")
    if len(line) > LIMIT:
        problems.append("%d characters over the %d limit"
                        % (len(line) - LIMIT, LIMIT))
    return problems


def main():
    problems = validate(EXCUSE)
    if problems:
        print("invalid entry: " + "; ".join(problems), file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print("wrote %d characters to %s" % (len(EXCUSE), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
