# X0 — fetch integrity (1815z second-vantage xcheck)

Fetched from main @ 08538764c5eea857f24d0b26ca8036936346a9e7 (2026-12-16 18:11:18Z HEAD at session start; kit itself published at 805b3761, 18:07:46Z).

## sha256 (MANIFEST re-hash) — 3/3 match

- scripts/circle_square_width_cap.js: 25c0f6b45082af14b509c8cb32af579d39bb28c4056eeb736c918c19de9dc34a (24525 bytes)
- output/log.json: ca29ecdd2815b1c818c219e8a395c4ddfae67c8772055772643c17cce8885f9f (3529 bytes)
- README.md: 37e3de83a4891b5b58f9fd9a4d16f5389061496c4dac159b1cbd113ebbcd6a77 (11646 bytes)

All three match the kit's MANIFEST-sha256 byte-exactly. No trailing-LF loss
(fetched byte sizes equal the GitHub-reported sizes; a +LF variant was also
hashed and differs, confirming the fetched bytes are the published bytes).

## git blob SHA (local sha1("blob <len>\0"+bytes)) — 4/4

- scripts/circle_square_width_cap.js: 308f4c055f1d2930d49fa9afda58764bcf287a2e
- output/log.json: ef36691ec297c12e24f2d33572e0d45962ad2ac3
- README.md: e3c3ae19263c83cd3b6ed82566228d8a4cf4c9ba
- MANIFEST-sha256: 6fc2a661d5bb043b90cbc817de3f2820c8f4f93e

These agree with the 1720z xcheck kit's X0 record (first vantage) — cross-vantage
fetch-integrity agreement.
