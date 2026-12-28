# DEF1-D8 law kit (0200z fast lane, 2026-12-28)

DEF1-D8 点 H(s-1, X, s-9) (sum(X)=s>=11, kappa=1) の完全クラス法則。
DEF1-D9 (K3594) 縦還元の A子 (x>=2 → x-1 の子 = H(s-2, A(X), s-10) =
DEF1-D8 点 of A(X)) を claim 化する。

## 法則 (claims_def1d8.js / xcheck_def1d8.py docstring 参照)

分類: r = #1s, Y = X∖1s (降順), mu = min(Y), par(s) = 2 if s 偶 else 0
(D9/D10 と同じ符号、OFF0-D7 の cP と逆)。

- ones: par(s)
- m1 [m]: m=2 → 1 (全 r); 他: r∈{0,2} → 0, r∈{1,3} → 1, r>=4 → par(s)
- p2: r=0,1 → 0; r=2 → 2; r=3 → 1; r>=4 → par(s)
- p3: r=0,1 → par(s); r=2 → 0; r=3 → 1; r>=4 → par(s)
- r>=4 (上記以外の全クラス): par(s) — 一様テール
- mu5: r∈{0,2} → 0; r∈{1,3} → 1
- mu4: r=0 → par(s); r∈{1,3} → 1; r=2 → 0
- mu3n1: r=0 → 1; r=1 → par(s); r=2 → 0; r=3 → 1
- mu3R: r=0: 非3部分=[4] → 1, 他 par(s); r=1 → par(s); r=2 → 0; r=3 → 1
- mu2: r=0: k=1 → (minR=3: par(s), minR>=4: 1), k>=2 → 0;
  r=1: k=1 → 0, R=[3] → 0, 他 par(s); r=2 → par(s); r=3 → 1

D9/D10/OFF0-D7 に比べて著しく単純: mu2 の r=0 が k と minR のみ、
r=1 が k=1 と R=[3] のみで決まり、mu3R の例外は [4,3^j] (j>=3) の
1 族のみ。

## 検証 (すべて engine pin 865b2f71 against)

1. census s=11..24: 7,199 族 bad=0 (census_def1d8.js + check,
   output/census_check.txt)
2. OOS s=25..30: 21,291 族 bad=0 (oos_def1d8.js per-s, output/oos_check.txt)
3. V4' 電池 (verify_v4prime_d9.js): DEF1-D9 = mex{def1d8claim A子 (NEW),
   engine B子 H(s-2,X∖1,s-9) (= DEF1-D7 点 of X∖1, 法則未整備),
   engine C子 1^H(s-2,X,s-11) (= deficit-2 D10 点, 法則未整備)} が
   s=12..30 全 28,434 族で engine H(s-1,X,s-10) とも既存 def1d9claim とも
   0 不一致 (output/verify_v4prime.txt)。
   → DEF1-D9 縦還元の A子が claim 化。B子・C子が残る engine 依存。
4. C子ショートカットの否定 (output/cchild-shortcut-refuted.txt):
   H(s-2,X,s-11) ≠ def1d10claim(s,X) (7,125/7,199 族で不一致)。
   R の 1 減で値は変わる (R 安定性ショートカットは存在しない)。
   deficit-2 D10 点は独立の法則化が必要。
5. TAMPER 7 摂動すべて検出 (14/14/5/260/4/364/7, output/tamper.txt)
6. 独立 Python xcheck (生再帰 Hraw + 法則の独立ポート, xcheck_def1d8.py):
   s=11..30 全 28,490 族 0 bad (output/xcheck.txt)

## Status

CLAIM (機械検証済み経験則), NOT a theorem。エンベロープ s<=30。

## ファイル

- engine.js (pin 865b2f71, K3593/K3594/K3595 キットと同一)
- claims_def1d8.js: 法則 (def1d8claim, par)
- census_def1d8.js: センサス生成 (s=SMIN..SMAX)
- oos_def1d8.js: 単一 s OOS 検証
- verify_v4prime_d9.js: V4' 電池 (DEF1-D9 縦還元 A子 claim-only)
- tamper_def1d8.js: TAMPER 7 摂動
- xcheck_def1d8.py: 独立 Python 検証
- output/: 上記 6 件の実行結果
