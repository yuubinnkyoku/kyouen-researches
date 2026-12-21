---
id: K1420
title: "AG(2,256) の k_all 初境界 [25,62] と q=64/128 探索声明: 方向意識greedy+shrink+drop-2 regrow+固定k swap-SA エンジン"
date: 2026-11-29
type: finite-geometry
status: complete
experiment: research/experiments/ag2q-kall-even-q-search-20261129/
declaration: d5910716
kit: cb1ad15e
amendment: 4c671b5e
---

# K1420: k_all(q) の偶数q探索と q=256 初境界

K1418の残課題「k_all(q=32/64/128) の厳密決定」とハイパーオーバルsectionレーンの q+2 系定理の間の空白を、seed固定決定的探索エンジン (Node, ksearch.js) で埋めた。AG(2,32) appendix はハイパーオーバルレーン (宣言 6cc949b0) の所有物で本項は触れない。q=256 は完全cap・全方向被覆とも出版上界が存在しなかった最初のサイズで、**k_all(256) ∈ [25, 62]** を与える。

## 結果

1. **k_all(256) ≤ 62 [WITNESS]**: seed 1、greedy 30 restarts (best 62 が 9/30)、drop-2 regrow・固定61 swap-SA は E=1 で止まる。62点witness は独立検証器 (桁ごとGF(2^8)多項式算術・新規開示、modulus 0x11d) で arc+complete+D=257 全PASS。**k_all(256) ∈ [25,62]** (下界25は K1410 補題A/B2/C first-admissible-k、lb_early.py が q=49..169 の出版値 12/13/15/18/18/18/20 を完全再現して q=256→25)。min-complete-cap(AG(2,256)) ≤ 62 も同時に成立。
2. **q=64 上界24の独立再現 [WITNESS]**: seed 1/2 で 24 (出版値と同値、別witness)。**k=23 は2 seed×計~700k iters SA で NOTFOUND [SEARCH]**、bestE 2。seed 3 では SA が k=24 で **E=1 準安定** (65方向全被覆+未攻撃点1) に達し E=0 に届かない: 「全方向被覆だが完全でない」配置がSAの強い停留点であることを初めて明示的に記録。k_all(64) ∈ [13,24] 不変。
3. **q=128 上界38未満不達 [SEARCH]**: 2 seed で best 39 (出版最小 38 を下回れず)。k=38 SA は9 runs すべて **bestE 1** で NOTFOUND。k_all(128) ∈ [18,38] 不変。
4. **q=16 較正 [CALIBRATION]**: greedy 20000 restarts 中 12 回 k=9 終端、既知の厳密値 k_all(16)=9 を再現。k=8 SA は bestE 6 (20+20 runs)。エンジンと出版K1418検証器の較正として G1-G3 すべて PASS。

## E=1 プレートューの構造観察 [HEURISTIC]

q64 k=24 (seed 3)・q128 k=38・q256 k=61 のすべてで SA の最良エネルギーが1で停滞: 全 q+1 方向被覆かつ未攻撃点1点。未攻撃点1点を攻撃する点を追加せずにswapで解消するには方向被覆を一時崩す必要があり、エネルギー地形上で深い袋小路になる。これは「全方向被覆+ほぼ完全」配置が探索の強い準安定になるという予想の根拠となる観察であり、定理ではない。次候補: 未攻撃点を直接攻撃する点と cap 内の点を同時swapする move operator。

## 検証

- G1: 出版K1418 3 witness (q16 k9 / q64 k24 / q128 k38) が verify_witness.py を通る (e≤7 は出版 verify_independent.py を verbatim import)。
- G2: 新規7 witness すべて独立検証 PASS + エンジン内 verifyFull (全secant再計算) PASS。
- G3: lb_early.py (K1410 補題ロジック verbatim・early-stop) 出版値完全再現 + q=256→25。
- G4: fresh_run.sh q16_s7 が全事前登録仕事を時間予算内で完了した run を byte-exact 再現 (`wall_ms`・`tag` の2 field のみ正規化、開示済み)。他6 run は wall-clock budget 打ち切りで SA run 数がマシン速度依存のため byte-exact 再現は主張しない (G2で担保)。
- fetch-back 15/15 (13 raw CDN sha256 + 2 republish は commit blob sha 一致)。kit 初回出版で lb_early.py・verify_witness.py の空白行計4行がtransport転写で欠落 (cb1ad15e)、4c671b5e で MANIFEST どおり byte-exact 再出版 (意味変更なし)。

## 備考

- 11x11 空盤・二石root・S2・全closure class は全時点 UNKNOWN・verdict 不消費。
- 主張は witness 存在による上界と探索声明のみ。下界は既存補題のみ。NOTFOUND は非存在主張ではない。
- 高速レーンの構造成果が 11×11 に直接効くものは本次になし (有限幾何bookkeeping)。
- 次候補: q64 の23存在/非存在に構造化initで挑む、q256 の 62 改善 (E=1 breakthrough operator)、q128 の独立37探索。
