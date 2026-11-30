[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/chnasa/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/chnasa/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

# Sum up 29 November's world news in one image

**Bounty:** https://make.fun/bounty/news-image-20261129 — $100, 50 paid places.
**Deadline:** Tuesday, 1 December 2026, 07:00 WIB.
**Status in this folder: PREPARED ONLY — NOT PUSHED, NOT SUBMITTED.**

This repository holds a program, not just a picture. `main.py` deterministically
generates `entry.png` (1024 x 1024, PNG, under 1 MiB) with no network access.
Layout and code are reused from the verified 28 Nov entry
(`~/workspace/bounties/news-image-20261128-repo/`); only the stories changed.

## Run

```bash
python3 main.py
# writes entry.png next to main.py
python3 main.py /tmp/out.png
# writes to the given path instead
```

Requirements: Python 3 and Pillow (tested on Python 3.12.3, Pillow 10.2.0,
DejaVu fonts from `/usr/share/fonts/truetype/dejavu/`). No other package,
no install, no network.

## Verify determinism and size (checked 29 Nov 2026, 10:28 WIB)

```bash
python3 main.py /tmp/a.png
python3 main.py /tmp/b.png
sha256sum /tmp/a.png /tmp/b.png
# the two hashes must be identical
```

Result: three runs byte-identical, SHA256
`c71a33c7663b52e4f3eec62e5bd9a9fcf485225880491e96816e6f011cc35eba`,
`entry.png` 1024 x 1024 RGB, 132,112 bytes (under 1 MiB).
Visual check passed: clean layout, no text overflow or clipping.

## What the image shows

Newspaper-style infographic, "The World in One Day — Sunday, 29 November 2026":
6 numbered headline cards in a 2 x 3 grid, plus a dark "Also on 29 November"
strip with 3 more briefs. 9 items, 5 continents (Europe, Asia, North and
South America, Middle East).

1. Spain votes in snap election, far right in sight of power — 38.7m voters,
   350 seats; polls put PP ~31% and Vox ~18%, together above the 176-seat
   majority, which could give Vox a cabinet role for the first time since Franco.
2. Airstrike on village school kills at least 30 (Myanmar, Magway) — school
   and monastery compound in Sinbaungwe hit during a religious ceremony;
   infant and schoolchildren among the dead; toll not independently verified.
3. Beijing: 'reunification' cannot be stopped (China / Taiwan) — after
   Taiwan's local elections, where the DPP doubled the cities and counties
   it controls but lost the Taipei mayoral vote.
4. Bus crash kills at least 9, injures 28 (Honduras, Comayagua) — bus plunged
   into a ravine after hitting a pickup truck on a steep, winding highway.
5. Hackers breach SAT administrator, expose data (USA, College Board) —
   AI-powered attack on account and financial-aid systems; names and emails
   of a small subset exposed; test scores not accessed.
6. Two Italians killed in drone attack on Kuwait — Rheinmetall Italia
   technicians (65 and 36) at a Skyguard air-defence site; Kuwait and Italy
   blame Iran; Tehran denies involvement.

Also on 29 November: Gaza (funerals for the two MSF staff killed outside a
clinic, bringing MSF staff killed in Gaza to 17), Brazil (police arrest
former Banco Master CEO Augusto Lima in a massive fraud probe), Iran (Iran
used Starlink in attacks on US forces, the Washington Post reports).

## Sources

Stories were taken from Reuters, Le Monde, CNN, WSJ, TBS News, SRN News and
BleepingComputer reporting on 28–29 Nov 2026, and cross-checked between at
least two of those outlets where noted on the image. Per-card sources are
printed on the image itself. No story was invented. Figures are as reported
on 29 Nov and change over time; the Myanmar toll and the Iran/Starlink claim
are labelled on the image as unverified / as reported.

## What is still missing before push and submit

1. **Push approval up front — ask pakdhe now, not at the deadline.**
   The 27 Nov entry was lost because the push question went unanswered.
   Create a NEW public repo under `chnasa` (e.g. `news-image-20261129`,
   created after the competition opened) and push `main.py`, `README.md`,
   and `LICENSE` in one commit. Do not reuse the 27 or 28 Nov repos.
2. **Build transcript.** The make.fun submit form requires a transcript
   bundle (agent session files plus `makefun-run.json`). It was not created
   in this local build.
3. **Wallet signing.** Submit requires signing with the wallet linked to
   the make.fun account (@choirunisa-ilma) and payout is in USDC on Solana
   only. That step needs pakdhe's explicit approval at submit time.
4. **Submit before the deadline** (Tue 1 Dec 2026, 07:00 WIB) through the
   form at https://make.fun/bounty/news-image-20261129 with the repo link
   and the transcript.
