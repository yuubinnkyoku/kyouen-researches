# n11-k283-end-refresh-repro-fiftieth

50th-host reproduction of the 48th host's k283-end frontier refresh,
from published bytes only. Full detail in the two 50th-host logs of
2026-12-01.

- Script: byte-clone of the published k22 refresh script f306885e...
  with exactly three regions changed (docstring note, CACHE path,
  expected cache sha). Clone sha256 d65f367b...; not republished here
  since the base script and the three changed regions are fully
  specified in the log.
- CACHE input: the reconstructed k283-end chain cache (7,191 rows,
  sha256 8f558d2e5e155f4a8335c2c5ed490ca6fd037fcea8867d77dcb5d3040183fd31),
  itself rebuilt from the published k20 head cache a6dfdd15... plus the
  published k21..k283 rows (k292-end pin 1df75202... reproduced
  byte-exactly first). The cache file is byte-reconstructible from
  published bytes; place it at scen/chain-k283-end.cache relative to
  the repo root to rerun.
- Five planning inputs (published elsewhere in this repo, sha-pinned by
  the script): dependency-graph 54f9c364..., update8 b658290a...,
  Board independent.py 954d3a10..., evidence policy 78655e94...,
  quarantine 81d23160....
- Run: python3 refresh.py (~60 s).
- Reproduced outputs, byte-exact with the 48th host: closure-classes.csv
  66d252b6..., per-root-coverage.csv 35dcfc4a..., probe-worklist.csv
  (63,906 rows) e06a1366...; refresh-summary.json 28fcc8b1... differs
  from the 48th host's acdc0939... only in the pins/merged_cache/path
  field (host kit directory name).
- The worklist is the class-frontier probe order (serving class,
  class_unknown_now, pre-validated legal). Head rows 1..15 = k284..k298
  (measured by the 48th host and the 50th host's two logs).

Status guards: standard 11x11 empty board UNKNOWN; all scratch rows
adoption-pending; no class or root claims.
