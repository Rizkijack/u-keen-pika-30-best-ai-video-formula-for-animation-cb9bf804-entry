"""Write the AI animation formula entry text to the output directory."""

import os
from pathlib import Path

TEXT = (
    "FORMULA: sheet+seed+ref in EVERY prompt. Sheet=Milo: orange tabby, big green "
    "eyes, blue knitted scarf, front/side/back. Seed 7142026, ref REF-MILO.png, "
    "frozen all video.\n"
    "TEMPLATE: '[sheet+ref+seed][action][camera][light][style] 1080x1920 9:16 "
    "24fps smooth motion, no morphing/extra limbs/watermark/text' + negative prompt. Fixed "
    "style: Pixar-style 3D, soft warm light.\n"
    "WORKFLOW: 1) freeze sheet/ref/seed 2) Runway Gen-4 image-to-video, seed "
    "locked (28 steps, guidance 7), motion brush=Milo only, slow dolly, 5s/clip 3) ElevenLabs "
    "voice-lock, one voice/character 4) DaVinci Resolve, -14 LUFS.\n"
    "SCENES: S1 Milo alone, gentle rain, lantern unlit, slow push-in. S2 same "
    "sheet/seed/ref, lantern lights warm gold, rain becomes sparkles. S3 same "
    "Milo+friends, one big umbrella, shared lantern light.\n"
    "SOUND: rain bed looped, one piano track ducked -6dB, same meow voice ID. "
    "CARRY: end-frame to next first-frame; reuse sheet/seed/ref/voice; verify "
    "face, scarf, eyes pre-export."
)


def _targets():
    places = []
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        places.append(Path(chosen))
    places.append(Path("/output"))
    places.append(Path(__file__).resolve().parent / "output")
    return places


def main():
    for base in _targets():
        try:
            base.mkdir(parents=True, exist_ok=True)
            (base / "entry.txt").write_text(TEXT, encoding="utf-8", newline="\n")
            return
        except OSError:
            continue
    raise SystemExit("no writable output directory")


if __name__ == "__main__":
    main()
