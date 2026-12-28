# DEF2-D10 law kit (0330z fast lane, 2026-12-28)

DEF2-D10 点 H(s-2, X, s-12) (sum(X)=s>=12, kappa=1) の完全クラス法則。
K3593 (DEF1-D10) の縦還元における最後の engine 依存 C子の法則化であり、
これにより DEF1-D10 点の再構成が完全 claim-only 化する (V3'''')。

## 法則 (claims_def2d10.js / xcheck_def2d10.py 参照)

分類は K3593..K3597 と同一 (r = #1s, Y = X∖1s 降順, mu = min(Y),
R = Y∖{2}, j = #2s, mn = min(R), sig = sum(R) 偶奇, n3 = #3s, n4 = #4s)。
値関数は par'(s) = 2 if s 奇 else 0 — DEF1 系の par(s) と反転している。

- ones: par'(s)
- m1 [m]: m=2 → 0 (定数), m=4 → 1 (定数), 他は r∈{0,2,4}→0, r∈{1,3}→1, r>=5→par'(s)
- p2 (2^j): j=3 → 1 (定数), 他は r∈{0,2,4}→0, r=1→1, r=3→2, r>=5→par'(s)
- p3 (3^j): r∈{0,4}→0, r=3→1, r∈{1,2} と r>=5→par'(s)
- 一様テール r>=5: par'(s)、例外は [3,2,1^r] (R=[3], j=1) → 1 のみ
- mu5 (min>=5): r=0 → (s 奇 ∧ mn=5) ? 2 : 0; r∈{1,3}→1; r∈{2,4}→0
- mu4 (min=4): r=0 → n4=1 → 1, R=[5] ([5,4^k]) → 1, [4,4,4] → 1, 他 par'(s);
  r=1 → par'(s); r=3 → 1; r∈{2,4}→0
- mu3n1 (3 が 1 個): r=0 → 4∈R ? par'(s) : 1, 例外 [5,4,3] → 1;
  r=1 → 0; r=2 → par'(s); r=3 → 1; r=4 → 0
- mu3R (3 が >=2 個): r=0 → R∈{[6],[5,4],[4,4,4]} (sum(R)=3|R|+3, 部品>=4
  の3つのタイト分割) ? par'(s) : 0; r=1 → par'(s), 例外 R=[4] ∧ n3>=4 → 0;
  r=2 → par'(s); r=3 → 1; r=4 → 0
- mu2 (min=2): r=3 → par'(s); r=4 → 0; r∈{0,1,2} は (sig, j, mn) 表:
  - sig0: j=1: mn=3→(0,2,1), mn=4→(0,0,1), mn>=5→(1,0,1); j>=2→(0,1,0)
  - sig1: j=1: mn=3→(0,0,1), mn=4→(2,0,1), mn>=5→(1,0,1);
    j=2→(0,1,2) (r=1 で R=[4,3]/[3,3,3] → 0);
    j>=3→(2,1,2) (r=1 で R=[4,3]/[3,3,3]→0, R=[5]→0; r=2 で R=[3] j>=4→1)

D10 系で際立つのは (a) 値関数が par(s) から par'(s)=2*(s%2) に反転、
(b) m1 の m=2/m=4 が s によらない定数、(c) r>=5 の一様テールが
[3,2,1^r] ただ1族の例外を除き全クラスで par'(s) に統一、
(d) mu2 の r<=2 表が DEF1-D9 の (sig,j,minR) 3-ベクトルより単純な
(sig,j,mn) 表に圧縮される点。

## 検証 (すべて engine pin 865b2f71 against)

1. census s=12..24: 7,143 族 bad=0 (census_def2d10.js, check_def2d10.js)
2. OOS s=25..30: 21,291 族 bad=0 (抽出に未使用の s の完全列挙)
3. V3'''' 電池 (verify_v3dprime3.js): DEF1-D10 = mex{def1d9claim A子
   (K3594/本レーン), def1d8claim B子 (K3596), 1^def2d10claim C子 NEW}
   が s=12..30 全 28,434 族で engine・K3593 def1d10claim 両方と 0 不一致。
   → DEF1-D10 縦還元が完全 claim-only 化。3法則 (K3593, K3594, K3596) と
   本法則が単一 mex で整合。
4. TAMPER 22 摂動すべて検出 (output/tamper_def2d10.out)
5. 独立 Python xcheck (生再帰・empty-fiber ショートカットなし + 法則の
   独立ポート): s=12..30 全 28,434 族 0 bad

## Status

CLAIM (機械検証済み経験則), NOT a theorem。エンベロープ s<=30
(far-OOS s>=31 は単一プロセス OOM のため未実施、チャンク化は次課題)。
11x11 空盤 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right;
check.py/build.py 未実行 (scheduled task, PC 到達不可)。

## Files

- engine.js (pin 865b2f71, K3593 キットと同一)
- claims_def2d10.js — 法則 (def2d10claim)
- census_def2d10.js — census 生成 (s=SMIN..SMAX, JSONL)
- check_def2d10.js — census/OOS 検査
- verify_v3dprime3.js — V3'''' 電池 (完全 claim-only DEF1-D10)
- claims_def1d9.js / claims_def1d8.js / claims_def1.js — 電池依存
  (K3594 等価再導出 / K3596 verbatim / K3593 verbatim)
- tamper_def2d10.js — TAMPER 陰性対照 22 case
- xcheck_def2d10.py — 独立 Python 検証
- output/ — 上記 5 電池の実行証拠
- MANIFEST-sha256

## Next

- far-OOS s=31..34 (チャンク分割) によるエンベロープ拡張
- DEF2-D9 / DEF2-D8 点 (DEF2-D10 の A子/B子) の法則化 → DEF2-D10 自身の縦還元
- OFF0-D10 B子 (K3590) との接続: DEF1-D10 の完全 claim-only 化により
  D10 レーンの残る engine 依存は DEF2 系の縦還元のみ
