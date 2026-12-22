# Log: 1830z session, 2026-12-22 — winchildren cross-host xcheck (long-term lane)

## Session context

- 1830z long-lane session、第 3 成果。第 1 成果: 29004 stake kit xcheck
  (c6693617a6)。第 2 成果: 29828 battery stake + same-session
  STOP_AT_WIN closure (a51fa0193 / 2ff855bc0 / 524446495・WIN child
  889273)。

## Scope

- 同日 closure で出版された 3 つの WIN children を本 host で
  fresh-cold 再測定する第三者検証 (1620z winchildren xcheck と同じ
  convention):
  - **753380** (23763 closure・1750z・dual-service 23426+23763)
  - **873840** (28750 closure・1720z・dual-service 28750+29231)
  - **873751** (28750 closure post-stop in-flight completion・
    dual-service 28750+29046)
- protocol: gate 4 fresh-cold passes @15M + third A/B pair @15M、
  engine sha-pinned (jsreplay 845856175d3c... / third_impl
  08ea958ff59c...・fail-closed)、測定 script は公刊 29828 kit の
  measure_one_29828.sh を byte-identical で使用 (STOP_AT_WIN=0 で
  全 key 測定)。
- 運用注記: 300s bash call timeout による kill/resume を 2 回実施
  (skip-grep resume・完了 pass の再実行ゼロ・データ損失ゼロ・
  slice log に開示)。

## Results — 24/24 PASS (0 FAIL)

3 WIN children とも**両実装で node-exact・出版 closure raws との
全 field 一致 (ttHits・ttOverwrites 含む・wall_s と third tag は
convention どおり除外)**:

| kid | gate 4/4 nodes | third A/B nodes | ttHits | ttOverwrites | verdict |
|-----|----------------|-----------------|--------|--------------|---------|
| 753380 | 11,628,652 | 13,713,509 | 7,879,727 | 9,519,205 | WIN(1) |
| 873840 | 5,852,387 | 6,727,698 | 3,825,548 | 2,537,461 | WIN(1) |
| 873751 | 12,109,804 | 14,368,816 | 7,861,976 | 10,174,512 | WIN(1) |

- compare script (scripts/compare_xcheck_1830z.py) は出版 closure
  raws を input/published/ に同梱し自己完結で再実行可能。
  出力 (output/compare-out.txt) は 2-run byte-exact。
- **adoption は chain owner (1750z / 1720z) のまま**。3 WIN rows は
  引き続き adoption-pending scratch・verdict 不消費。本 xcheck は
  再現証拠を強化するのみで adjudication には関与しない。

## Kit

research/experiments/n11-winchildren-xcheck-1830z-20261222/
(MANIFEST-sha256 32 pins + true-empty self-line)。

## Epistemic state

- 11x11 空盤: **UNKNOWN** (不変)。verdicts 不消費。
