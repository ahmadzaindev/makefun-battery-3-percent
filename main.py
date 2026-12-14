"""What Your Phone Battery Really Thinks of You.

Gate: entry.txt 1-200 chars, brief asks 25 words or fewer. Judge:
battery at 3% judging owner's choices, real laugh, one specific
everyday moment, weary-gadget voice, fewest words.
"""

import os

LIMIT = 200

CANDIDATES = [
    "I am at 3% because you used your phone too much today.",
    "3% left. You filmed 40 minutes of a concert you'll never rewatch, then asked me for directions home.",
    "3%: you doomscrolled your ex's wedding, liked nothing, learned nothing, and now need me for the train ticket.",
    "At 3% after 214 photos of the same sunset. The sunset was fine. You were the storage problem.",
    "3% left, and you spent my best hours on a flashlight app in broad daylight.",
]

# One specific everyday moment; 25 words max; weary witness voice.
MOMENT = ["40 minutes of a concert", "never rewatch", "directions home",
          "doomscrolled", "214 photos", "flashlight app"]
BAD = ["used your phone too much"]


def score(text):
    low = text.lower()
    points = 0
    points += 6 * sum(w in low for w in MOMENT)
    points += 6 if low.startswith("3%") else 0
    points -= 12 * sum(w in low for w in BAD)
    if len(text.split()) > 25 or len(text) + 1 > LIMIT:
        points -= 1000
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand.split()):2d} words  {cand}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: exactly one line"
    assert len(best.split()) <= 25, "gate: 25 words or fewer"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
