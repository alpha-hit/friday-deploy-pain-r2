#!/usr/bin/env python3
"""One Line, Real Pain: Deploying on a Friday -- round 2 polish.

Brief: one original, funny line about deploying code on a Friday,
at most 140 characters. A judge compares lines two at a time,
humor first and originality next.

Round 1 ranked 3301/4109 (about 41.6%) with a wedding-rehearsal
pager and a postmortem that wrote itself. That whole family --
wedding, postmortem, checkout down, worked in staging -- is
burned, so round 2 changes the mechanism of the pain entirely:
not an outage that pages somebody, but a dashboard that lies.

WIN METHOD -- three original candidates drafted in-session:

A. "Shipped Friday 4:52pm before the freeze; by 4:57 the
   unannounced pricing page was live, screenshotted, and
   legally binding-ish."
   Rejected: "success is the pain" and "binding-ish" are fresh,
   but the laugh needs a beat of legal reasoning, and a pricing
   page reveal is a marketing accident more than deploy pain.

B. "Friday's deploy swapped Save and Delete for 38,412 users;
   by Saturday support was just replying, 'Yes. We saw your
   screenshot too.'"
   Rejected: the exact user count and the deadpan support reply
   are concrete, but swapped-button UI jokes are well worn, and
   the quoted reply spends characters explaining the fallout
   instead of landing one twist.

C. "Shipped Friday 5:01pm; the status page stayed green all
   weekend -- because it was the only service we'd actually
   taken down."
   CHOSEN: one exact time, one calm green dashboard held for a
   whole weekend, then the reversal in the final clause -- the
   reassurance itself was the outage. No pager, no rollback, no
   weekend-plans lament: the pain is discovering on Monday that
   your proof everything was fine was the one thing that died.
   Tightest of the three and the twist is the last word.
"""

import hashlib
import os
import sys

LINE = (
    "Shipped Friday 5:01pm; the status page stayed green all "
    "weekend \u2014 because it was the only service we'd actually "
    "taken down."
)

MAX_CHARS = 140
# Beats in order: the ship time, the green lie, the reversal.
BEATS = ("5:01pm", "status page stayed green", "all weekend",
         "only service", "taken down")
# Angles burned in round 1 or banned for this polish.
BANNED = ("wedding", "postmortem", "checkout", "staging",
          "rollback", "pager", "on-call")


def check(line):
    """Refuse to ship anything that breaks the brief's shape."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters")
    if not line.endswith("."):
        raise ValueError("entry must end with a full stop")
    lowered = line.lower()
    for word in BANNED:
        if word in lowered:
            raise ValueError("burned angle present: " + word)
    order = [line.index(beat) for beat in BEATS]
    if order != sorted(order):
        raise ValueError("beats out of order")
    # Pinned shape of the chosen line, so any accidental edit
    # fails loudly instead of shipping quietly.
    if len(line) != 123 or len(line.split()) != 21:
        raise ValueError("pinned length changed")
    digest = hashlib.sha256((line + "\n").encode("utf-8")).hexdigest()
    if digest != "17e28a6fe374f2e27c8f6be4f6654e9094024d294cb82e11817c693de782a31d":
        raise ValueError("pinned digest changed")
    return line


def output_path():
    """Grader output dir when present, else beside this file."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir and os.path.isdir(env_dir):
        return os.path.join(env_dir, "entry.txt")
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    line = check(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as fh:
        written = fh.read()
    if written != line + "\n":
        raise ValueError("read-back does not match the line")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
