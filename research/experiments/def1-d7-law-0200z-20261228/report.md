# DEF1-D7 law kit (0200z fast lane, 2026-12-28)

DEF1-D7 点 H(s-1, X, s-8) (sum(X)=s>=11, kappa=1) の完全クラス法則。
DEF1-D9 (K3594) 縦還元の B子 (1 除去の子 = H(s-2, X∖1, s-9) =
DEF1-D7 点 of X∖1) を claim 化する。これで A子 (def1d8claim, K3596) と
合わせ、DEF1-D9 縦還元の A子・B子が両方 claim-only になった。

## 法則 (claims_def1d7.js / xcheck_def1d7.py docstring 参照)

分類: r = #1s, Y = X∖1s (降順), mu = min(Y), par(s) = 2 if s 偶 else 0
(D8/D9/D10 と同じ符号)。

- ones: 0 (D8 の par(s) と違い定数 0)
- m1 [m]: m=3 → 1 (全 r, in-domain r>=8); 他: r∈{0,2} → 1,
  r=1 → 0, r>=3 → par(s)
- p2: j=2 → 1; 他 r<=2 → 1, r>=3 → par(s)
- p3: r=0 → 0; r=1 → par(s); r=2 → 1; r>=3 → par(s)
- mu4/mu5 (同一則): r∈{0,2} → 1; r=1 → 0; r>=3 → par(s)
- mu3n1/mu3R (同一則): r=2 → 1; 他 (r=0,1, r>=3) → par(s)
- mu2: r=0: k=1 → (minR=3: par(s), minR>=4: 0),
  k>=2 → (R=[4] or R=[3,3] → par(s), 他 1);
  r=1,2 → 1; r>=3 → par(s)

mu2 の r=0 例外族 {4,2^k} と {3,3,2^k} は s 常時偶 (4+2k, 6+2k) なので
par(s)=2、すなわち例外は「値 1 でなく 2」の意味で効く。
D8 (K3596) に続き mu3n1/mu3R が同一則、mu4/mu5 が同一則。

## 検証 (すべて engine pin 865b2f71 against)

1. census s=11..24: 7,199 族 bad=0 (census_def1d7.js + check,
   output/census_check.txt)
2. OOS s=25..30: 21,291 族 bad=0 (oos_def1d7.js per-s, output/oos_check.txt)
3. V4'' 電池 (verify_v4dprime_d9.js): DEF1-D9 = mex{def1d8claim A子
   (K3596), def1d7claim B子 (NEW), 1^H(s-2,X,s-11) C子 (engine,
   deficit-2 D10 点, 法則未整備)} が s=12..30 全 28,434 族で
   engine H(s-1,X,s-10) とも既存 def1d9claim とも 0 不一致
   (output/verify_v4dprime.txt)。
   → DEF1-D9 縦還元の残る engine 依存は C子のみ。
4. TAMPER 7 摂動すべて検出 (14/14/5/604/184/203/7, output/tamper.txt)
5. 独立 Python xcheck (生再帰 Hraw + 法則の独立ポート,
   xcheck_def1d7.py): s=11..30 全 28,490 族 0 bad (output/xcheck.txt)

## Status

CLAIM (機械検証済み経験則), NOT a theorem。エンベロープ s<=30。

## ファイル

- engine.js (pin 865b2f71, K3593..K3596 キットと同一)
- claims_def1d7.js: 法則 (def1d7claim, par)
- census_def1d7.js: センサス生成 (s=SMIN..SMAX)
- oos_def1d7.js: 単一 s OOS 検証
- verify_v4dprime_d9.js: V4'' 電池 (DEF1-D9 縦還元 A+B子 claim-only)
- tamper_def1d7.js: TAMPER 7 摂動
- xcheck_def1d7.py: 独立 Python 検証
- output/: 上記 5 件の実行結果
