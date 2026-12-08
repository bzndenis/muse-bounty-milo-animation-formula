# Scene-Locked: The Milo Animation Formula

make.fun bounty: https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d
Prize: $2 total, 3 places (1st $0.91, 2nd $0.64, 3rd $0.45). Entry FREE.
Deadline: Wed 9 Dec 2026 12:25 WIB (05:25 UTC).

## Entry

- `main.py` — deterministic, stdlib only, no network. Writes the animation
  formula text to `/output/entry.txt` (974 ASCII chars; gate requires
  1–1000 UTF-8 chars, not only whitespace).
- The formula covers all five judge criteria in order: a scene-by-scene
  prompt template for Milo the Orange Cat and the Rain Lantern, a character
  lock (same cat description pasted verbatim in every scene), a sound lock
  (rain ambience + lantern hum under every scene), a concrete workflow with
  tool chain and settings (Midjourney v6 keyframes, Runway Gen-4 animation,
  Topaz 4K upscale, DaVinci Resolve grade), and a visual lock (teal-blue
  rain vs amber lantern light, slow push-in, eye-level camera).

## Repo

- `bzndenis/muse-bounty-milo-animation-formula` (public).
- Root commit holds only `.makefun/freshness.json` (drand quicknet anchor
  fetched after the bounty opened 8 Dec 2026 05:23 UTC).
- Judged by pairwise AI judge (house template judged-artifact); entries
  are compared two at a time on the five criteria above.

## Verification (local, 8 Dec 2026 ~12:30 WIB)

- `python3 main.py` writes `/output/entry.txt`, 974 chars, ASCII, non-blank.
- Output file is byte-identical to `ENTRY_TEXT` in `main.py`.
- `python3 -m py_compile main.py` passes.
