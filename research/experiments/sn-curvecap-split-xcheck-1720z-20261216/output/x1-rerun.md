# X1 — published script re-run (3x, Node v22.23.5)

Command: `node scripts/sn_curvecap_split.js <out>.json` on the fetched pristine kit
(blob SHA ef5e001f, MANIFEST sha256 0f7db2eb… verified before running).

| run | rc | stdout | allPass | checks |
|---|---|---|---|---|
| 1 | 0 | allPass=true checks=11 | true | 11 |
| 2 | 0 | allPass=true checks=11 | true | 11 |
| 3 | 0 | allPass=true checks=11 | true | 11 |

Comparison: JSON-normalized (strip meta.generated and per-check ms) vs published
output/log.json (blob 8f03be48, sha256 396656f2…): identical on all 3 runs.

Kit output/log.json untouched after all runs (sha256 396656f2bf7038ddeb5690c2d7ce6a78935d1051bd7b678adc69fc1772efcd4d re-verified).
