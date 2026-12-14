#!/usr/bin/env python3
"""Write the make.fun entry text to entry.txt."""
import os
from pathlib import Path

ENTRY = """LOCK THE LOOK
1 Sheet: lock 5 anchors, never edit: silhouette, face, hair/hat, palette(3 hex), prop. Nori: teal frog, cream belly, orange scarf, lantern, chipped left tooth.
2 Refs: front/side/back/3-4 + neutral/grin/shock, plain bg, same light. Image refs every shot; never text-only.
3 Template (verbatim, swap action only): [Nori+anchors]+[action]+[locked medium,35mm]+[same room/light]+[neg:no redesign/new clothes/extra limbs/morph].
4 Continuity: same model/version+seed family, wardrobe locked (scarf+lantern), props same side, reuse bg plate. 4 takes, pick anchor-true, chain last frame as next first.
5 Voice: one licensed/cloned voice, fixed pitch/speed; guide first, lip-sync to it; same room tone/music; small mouth, no shouting closeups.
6 QC/export: freeze-check anchors/tooth/scarf/hands; reject drift, upscale after QC; 1080x1920/16:9,24fps,sRGB,captions last.
7 Drift: raise ref weight, 3-5s shots, drop synonyms (frog/toad), restate negatives, regenerate; never patch wrong face.
"""


def validate(entry: str) -> None:
    """Gate: 1-1000 chars including the single trailing newline."""
    if not entry.endswith("\n") or entry.endswith("\n\n"):
        raise ValueError("entry must end with exactly one trailing newline")
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry length {len(entry)} outside gate 1-1000")
    if "\r" in entry:
        raise ValueError("entry must use LF line endings only")


def main() -> int:
    validate(ENTRY)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dir = Path(env_dir)
    elif Path("/output").is_dir():
        out_dir = Path("/output")
    else:
        out_dir = Path.cwd()
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_bytes(ENTRY.encode("utf-8"))
    # Read-back verification: bytes on disk must match exactly.
    on_disk = path.read_bytes()
    if on_disk != ENTRY.encode("utf-8"):
        raise RuntimeError(f"read-back mismatch for {path}")
    validate(on_disk.decode("utf-8"))
    print(ENTRY, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
