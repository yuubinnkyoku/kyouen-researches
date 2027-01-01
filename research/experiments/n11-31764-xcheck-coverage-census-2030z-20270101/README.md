# n11-31764 xcheck coverage census (2030z, 2027-01-01)

Census of third-party xcheck kit coverage for the n11-31764 battery
(research/experiments/n11-31764-battery-0030z-20270101/, verdict CSV
`costchild-verdict-31764.csv`, git blob `0b9008742044b5811691148257fc281193173e56`, 63 keys).

## Question

Does every battery key have at least one independently verifiable xcheck kit
under `research/experiments/n11-31764-xcheck-*`? Any kit outside the battery
key set (stray/extra)? Any key covered more than once?

## Method

1. **Battery keys**: extracted the 63 six-digit keys from the battery verdict
   CSV (`cut -d, -f2 | tail -n +2 | sort -u`).
2. **Kit enumeration**: GitHub code search for `xcheck_verify_31764
   repo:yuubinnkyoku/kyouen-researches` (3 result pages, total_count 217) at
   2027-01-01 ~21:0xZ; each verifier file names exactly one KID. Code-search
   index lags the newest pushes, so the 3 most recently pushed kits were
   additionally verified by direct path fetch (blob SHA match):
   - 635923: verifier blob `4603e3b8ce5c6e348f8aa0c0e2ba97a16ddc4ff5`
   - 917625: verifier blob `588f2853708a84168271acbd838cbc8a1a76c301`
   - 856104: verifier blob `2d4aab210ce684c47cc6ab950f85e450a62e50a5`
3. **Diff**: battery set minus kit set = missing; kit set minus battery set =
   extra; duplicate coverage counted from the kit set.

## Result

- Kits found: **64** (60 via code search + 3 via direct verification; one key
  has two kits).
- Coverage: **63 of 63 battery keys covered (100%)**.
- Missing: **NONE**. Extra (stray kits outside battery set): **NONE**.
- Multi-covered: **872738 only** (two independent kits from two different
  lanes, 1045z and 1120z; both full batteries, byte-identical published rows).

## Scope note

This census covers *measurement reproducibility infrastructure* only. The
11x11 empty board remains UNKNOWN. Verdicts from the battery are NOT
consumed; WIN/LOSS adjudication is the chain owner's exclusive right.
