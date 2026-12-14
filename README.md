# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/laithzz21/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/laithzz21/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entered on make.fun ref=5kda0hwb

A reusable AI-video formula for keeping an animated character recognizable
across shots: character sheet and identity anchors, reference images, a
verbatim shot template, continuity (seed, wardrobe, background plate),
voice/lip-sync/sound, QC/export, and drift troubleshooting — illustrated
with an original character, Nori the teal frog.

## Run

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR`, else `/output` if it exists,
else the current directory. Validates the 1–1000 character gate (including
the trailing newline) and verifies the file by reading it back.
