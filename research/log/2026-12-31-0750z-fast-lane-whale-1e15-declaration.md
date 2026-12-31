# 2026-12-31 0750z fast lane 宣言: search6@1e15 whale 実行 (publish-then-execute)

本レーン (0750z fast lane) は K8282 (0633z lane, commit 35ca58aa) の直接継続として、
F=6 系 (K_min=6) 11 mults {35,49,70,98,105,126,140,147,175,189,196} の
search6@1e15 拡張を実行する。他の並走レーンは本スコープを重複実行しないこと。

## 宣言スコープ

- (a) **whale 本体 (p=17, v_17 ∈ {6..9})**: whale6_patterns.js (出版済み・1e12 で
  EXACT MATCH 検証済み) を Smax=1e15 で実行。80 ケース。
- (b) **partA (p ∈ [41,1e4])**: partA_smallprimes.js (出版済み) を Smax=1e15 で
  実行。~442k 候補の直接全素因数分解。
- (c) **gap6 (p ∈ (1e4, 1e5])**: pbound = (1e30+8)^(1/6) = 100,000 (K8280 erratum
  方式)。直接 (c,p) 正方形判定 (gap6_check_1e15.js、高速 isqrt = float prefilter
  + BigInt 確定。1e14 で出版済み出力と field-for-field 一致で検証) と Hensel 経路
  交叉検査 (gap6_crosscheck.js) の二重経路。
- (d) **ヒットの三方向検証** (combo_verify_big.js / window_scan.js = 出版済み
  chunk 実行器と同一ロジック) と ladder_table 11 行更新、K 項目出版。

## 被覆論証 (1e15)

各対象 mult は K_min=6 なので、span はある split 素数 p ≤ (1e30+8)^(1/6) = 1e5
の p^6 | s^2+8 を持つ。(a)+(b)+(c) で p ≤ 1e5 を漏れなく分解被覆。
S=1 側は出版済み pell60 (≤1.21e46) に含まれない。最大指数 ≥ 10 は出版済み
scan_10@1e17 等 (≤1e17 ⊇ 1e15) の hits を 11 mults で grep し 0 行。

## 実行時点の暫定観測 (a) の部分実行で既に得られているもの

- **mult=35 の初出 s = 674,227,909,592,904** (6.74e14; s^2+8 = 2^3 * 17^6 * 41^4
  * 833094965771017, D=70, S=0, パターン {6,4,1}) — combo 検証 PASS
  (combos=70, hits=35, selfConj=0)、素朴窓掃引でも行一致。
  従来の不在境界 1e14 (K8282) と合わせて初出確定の見込み。残りのケース
  完了後に全ヒット確定・検証する。

## エピステミック状態

11×11 空盤 UNKNOWN。verdicts 不消費・全行 adoption-pending scratch・WIN/LOSS
判定は chain-owner 専権。check.py/build.py は sandbox に repo tooling がない
ため未実行 (生成領域は不編集)。有限計算の主張は Smax=1e15 に限定。
