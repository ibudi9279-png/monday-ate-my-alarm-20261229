"""Monday excuse one-liner entry.

Candidate selection (see build-log.md): twelve human-confession candidates
were drafted and scored against the winner pattern — a specific shame the
speaker admits, a named second actor who has already reacted, an exact
hour, one gag only, and a closing phrase of at most six words. The cat /
standup line won: Priya has already texted her verdict, 9:05 pins the
moment, and "Camera on." lands the irreversible consequence in two words.
No speaking alarm and no generic snooze gag, per the day's device split.
"""
import os
import sys

LINE = (
    "I woke at 9:05 to my cat on my chest and Priya texting "
    "'Nice of him to join standup.' I'd joined from bed, on mute. Camera on."
)


def check(text):
    # Tested locally twice (byte-identical, 126 bytes); guard also rejects
    # edge whitespace so the judged text is exactly the line, nothing more.
    if not text.strip():
        return "blank"
    if text != text.strip():
        return "edge whitespace"
    if "\n" in text or "\r" in text:
        return "not one line"
    if not 1 <= len(text) <= 160:
        return "length outside 1..160 characters"
    return None


def main():
    problem = check(LINE)
    if problem:
        print(f"gate check failed: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
