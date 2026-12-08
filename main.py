"""Scene-Locked: The Milo Animation Formula - make.fun entry.

Writes the formula text to /output/entry.txt. Deterministic, stdlib only,
no network. The text is 974 ASCII chars (gate: 1-1000 UTF-8 chars).
"""

import os

ENTRY_TEXT = """MILO FORMULA: Scene-Locked Animation

CHARACTER LOCK (paste verbatim into every scene prompt): Milo, small orange tabby cat, round face, big amber eyes, white chest patch, red scarf; same proportions, same palette, never redesigned.

PROMPT TEMPLATE: [Scene N: place + action] + CHARACTER LOCK + [look: amber lantern glow vs blue rain] + [camera: slow push-in, eye level] + [sound: rain + lantern hum].

SOUND LOCK: light rain and a low lantern hum run under every scene; gentle piano motif returns each scene; only purrs and meows, no voiceover.

WORKFLOW: 1) storyboard 8 scenes: rainy street, Milo finds the lantern, glow spreads, town lights up; 2) keyframes in Midjourney v6 --ar 16:9 --seed 4242 --style raw; 3) animate in Runway Gen-4, 24fps, motion 5, camera locked; 4) upscale Topaz 4K; 5) edit in DaVinci Resolve, teal-orange grade, -16 LUFS.

VISUAL LOCK: teal-blue rain against amber lantern light in every frame; verify each scene against CHARACTER LOCK first.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    print("wrote /output/entry.txt:", len(ENTRY_TEXT), "chars")


if __name__ == "__main__":
    main()
