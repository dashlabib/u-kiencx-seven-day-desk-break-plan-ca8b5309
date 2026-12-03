"""Seven-Day Desk-Break Plan — make.fun bounty u-kiencx-seven-day-desk-break-plan-ca8b5309.

Writes the entry text to /output/entry.txt (UTF-8, 990 characters, within the
gate of 1-1000 characters). One short routine per day, five minutes or less,
no equipment: stretches, eye rest, posture work and a breathing reset, each
day naming the exact moves, holds/reps and the time in the workday to do it.

Stdlib only. Run: python3 main.py
"""

import os

ENTRY = (
    "Seven-Day Desk-Break Plan - 5 minutes a day, no equipment.\n"
    "Day 1 - Neck & shoulders (10:30): chin tucks x10, hold 3 sec; "
    "shoulder rolls x10 each way; ear-to-shoulder stretch, hold 15 sec each side.\n"
    "Day 2 - Eyes (11:00): 20-20-20: every 20 min look 20 ft away for 20 sec; "
    "slow blinks x10; cover eyes with palms for 20 sec.\n"
    "Day 3 - Back (14:00): seated twist, hold 15 sec each side; "
    "chair cat-cow x8; stand, hands on hips, gentle back bend, hold 10 sec.\n"
    "Day 4 - Breathing (15:30): box breathing: in 4 sec, hold 4, out 4, hold 4, "
    "x4 rounds; drop shoulders on each exhale.\n"
    "Day 5 - Hips & legs (10:30): seated march x20; ankle circles x10 each way; "
    "calf raises x15; slow sit-to-stand x5.\n"
    "Day 6 - Posture (11:00): sit tall, chin tucks x10; "
    "shoulder-blade squeeze, hold 5 sec, x8; stand tall 30 sec, weight even on both feet.\n"
    "Day 7 - Full reset (14:00): one minute each: neck rolls, eye rest, "
    "seated twist, box breathing.\n"
    "Every day, finish with 3 slow breaths and a 20-second look out the window.\n"
)


def main() -> None:
    """Write the plan to /output/entry.txt, honouring the gate (1-1000 chars)."""
    text = ENTRY
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} characters, outside the 1-1000 gate")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {out_path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
