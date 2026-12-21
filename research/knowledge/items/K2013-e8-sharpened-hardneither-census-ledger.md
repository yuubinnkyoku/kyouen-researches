---
id: K2013
title: "e8 sharpened hard-neither センサス台帳: e7キットの全入力をsha256ピンで再利用し95分岐117,170類を再列挙、3基準（K1994系F: 16,646 / 系F′: 26,422 / 系F″cap: 39,390 of 44,254 MIXED）でhard-neither計数、all-hard分岐 21/21/40（capで新規19分岐の完全還元、C奇数40分岐すべてall-hard・命題G″違反0）、実現hard-neitherは3基準とも2類（pos(89,17)、両側界 2 ≤ #neither軌道 ≤ 36 不変）、F″直接検査56点すべてneither・違反0、精密系Iクロス表（PURE+1/hard 884点ちょうどflip・PURE−1/hard 884点ちょうどmain・PURE0 156点both・cap-open 292点すべてboth・MIXED both 0点、定理保証セル違反0）、軌道walk観察（per-unit escape flag・v_ℓ(w²+1) 172/172軌道で一定、奇単位のescape flagは補題Jで常にfalseと昇格）"
kind: computation
status: computed
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, neither]
aliases: [e8 sharpened hard-neither census, cap-hardneither census, 40 all-hard branches, refined PURE validity cross-tab]
relations:
- type: verifies
  target: K2012
  note: 命題G″（C奇数40/40 all-hard・違反0）・系F″（実現点56点すべてneither・違反0）・精密系I（定理保証セル違反0）を95分岐有限宇宙で機械検証
- type: supports
  target: K1998
  note: 系H両側界の実例 pos(89,17) はcap基準でも不変（実現hard-neither 2類、2 ≤ #neither軌道 ≤ 36）
- type: related
  target: K1999
  note: e7センサス（hardF=16,646・all-hard 21）を同一ピン入力から完全再現（realizedMixed 95/95・canonicalKnown 95/95・all-hard 21/21・accidental 0）し、cap基準の計数へ更新
- type: related
  target: K1992
  note: e4閾値PASS分岐 neg(2137,1220)/neg(46804,28013)/pos(8753,850) がcap-all-hard（構造的説明）
artifacts:
- path: research/experiments/e8-sharpened-hardneither-20261209/scripts/e8_sharpened_hardneither.js
  role: verifier
  note: S0-S7 はe7の状態を同一ピン入力から再導出し e7.log と機械照合、S8/S8b で3基準センサス、S9 で精密系I、S10 で命題G。TOTAL_BAD=0、run1/run2 byte-identical（log sha256 3b695da5…）
- path: research/experiments/e8-sharpened-hardneither-20261209/README.md
  role: derivation-record
- path: research/experiments/e8-sharpened-hardneither-20261209/MANIFEST-sha256.txt
  role: manifest
---

# e8 sharpened hard-neither センサス台帳（K2013）

## 手法と入力

e7キット（K1999）の全入力をsha256ピンで再利用（e3キット7ファイル・
e4.log・e7.log、不一致は即座bad）。S0-S7でe7の状態を同一入力から
再導出し、e7.logのS9/S10行・all-hardリストと機械照合:
realizedMixed 95/95、canonicalKnown 95/95、all-hard 21/21、
accidental 0。列挙: 117,170類、bound照合95/95、dichotomy失敗0。
点: census 412・brute 124（|w| ≤ 25,000）・walk 2,236（172軌道・
35分岐・±6 step）。決定論的、実行約6秒、2回実行byte-identical。

## 主結果（K2012の3基準）

| 基準 | hard-neither類 | all-hard分岐 |
|---|---|---|
| F（K1994系E・全決定単位hard） | 16,646 | 21 |
| F′（両側・系E hard） | 26,422 | 21 |
| F″（両側・cap-hard） | **39,390** | **40** |

- F″-soft残り 4,864類は「soft側の決定単位が 2単位 j=t−1 ただ1個」。
- **新規all-hard 19分岐**（cap基準・完全還元目標）: neg(101,52),
  neg(10996,7877), neg(128644,98093), neg(1338397,1020548),
  neg(142297,72164), neg(17305348,12046613), neg(2137,1220),
  neg(24373,12356), neg(257,148), neg(46804,28013), neg(54793,38132),
  neg(67076,46693), neg(697,356), neg(8465,8356), pos(2957,10),
  pos(46705,24578), pos(554,109), pos(8753,850), pos(9962,6997)。
- **命題G″機械検証**: 95候補中の奇C分岐40個すべてcap-all-hard、違反0。
  e4閾値PASS分岐 neg(2137,1220)（18類）・neg(46804,28013)（204類）・
  pos(8753,850)（6類）の構造的説明。neg(17305348,12046613) は
  4,788 MIXED類の完全還元に。
- **実現hard-neither**: 3基準とも2類（pos(89,17)、窓内確認neither軌道）。
  両側界 2 ≤ #neither軌道 ≤ 36 は不変。pos(89,17) の hardF″ = 24
  （残り12 soft類は 2単位 t=3, j=2 側）。
- **F″直接検査**: census+brute+walk 全点のうち F″-hard類に落ちる56点は
  すべてneither、違反0（F・F′と同じ56点、新規hard類は窓内未実現）。
- **精密系Iクロス表**（2,600点、定理保証セルは違反でbad）:
  PURE+1/hard 884点すべてflip、PURE−1/hard 884点すべてmain、
  PURE0 156点すべてboth、cap-open PURE類 292点すべてboth
  （692+692類中窓内実現9+9類）、MIXED main=164/flip=164/both=0/neither=56、
  違反0。
- **軌道walk観察**（有限・非定理）: per-unit escape flag と
  per-unit v_ℓ(w²+1) は172/172軌道で一定。奇単位のescape flagは
  補題Jにより常にfalseと昇格（定理）。

## エピステミック状態

- 本項目は有限計算（computed）。全称主張はK2012（proved）が正本。
- all-hard分岐は完全還元（大域neither自由 ⟺ 全MIXED類未実現）であり
  大域neither自由の証明ではない。実現判定は長期レーン。
- 11×11空盤はUNKNOWN（消費しない）。verdicts不消費。
  check.py/build.py 未実行（repo checkoutなし・パソコン到達不可）。
