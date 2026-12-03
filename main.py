"""Seven-Day Desk-Break Plan — entry program.

Writes one short seven-day desk-break plan for office workers to
/output/entry.txt, inside 1000 characters.

The plan gives one routine per day, five minutes or less, no
equipment: neck and shoulders, eye rest, posture, spine, a breathing
reset, hips and legs, then a full reset on Sunday. Safety comes
first — the plan opens with "move gently; stop if anything hurts" —
and every day is specific enough to follow cold (counts, holds and
reps included) while staying easy for a beginner. A desk worker can
read any single day's line and do it right away, no setup, no gear.
"""

import os
import sys

MAX_CHARS = 1000

TEXT = """Seven days, five minutes, no equipment. Move gently; stop if anything hurts.
Mon \u2014 Neck & shoulders: slow neck half-circles, 5 each way, then 10 shoulder rolls.
Tue \u2014 Eyes: look out a window 20 seconds, then 10 slow blinks; repeat 3 times.
Wed \u2014 Posture: stand tall, squeeze shoulder blades 5 seconds, 10 reps; chin tucks, 10 reps.
Thu \u2014 Spine: seated twist each side, hold 20 seconds; cat-cow in your chair, 8 rounds.
Fri \u2014 Breathing reset: in 4, hold 4, out 6 \u2014 6 slow rounds, shoulders down.
Sat \u2014 Hips & legs: stand, 10 slow squats to your chair; calf raises, 15 reps.
Sun \u2014 Full reset: 2 minutes of easy stretching, top to toe, then one slow breath and log off."""


def validate(text: str) -> str:
    """Return the entry text, or raise if it breaks the gate's limits."""
    entry = text.strip()
    if not entry:
        raise ValueError("entry must not be blank")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}")
    for day in ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"):
        if day not in entry:
            raise ValueError(f"entry must cover all seven days (missing {day})")
    lowered = entry.lower()
    for element in ("neck", "eyes", "posture", "spine", "breathing"):
        if element not in lowered:
            raise ValueError(f"entry must cover {element}")
    if "stop if anything hurts" not in lowered:
        raise ValueError("entry must carry the safety note")
    if "five minutes" not in lowered or "no equipment" not in lowered:
        raise ValueError("entry must say five minutes or less, no equipment")
    return entry


def main() -> int:
    try:
        text = validate(TEXT)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
