# DEF1-D9 law kit (0200z fast lane, 2026-12-28)

DEF1-D9 点 H(s-1, X, s-10) (sum(X)=s>=11, kappa=1) の完全クラス法則。
K3593 (DEF1-D10) の A子に相当する点で、OFF0-D9 還元の C子を claim 化する。

## 法則 (claims_def1d9.js / xcheck_def1d9.py の docstring 参照)

分類: r = #1s, Y = X∖1s (降順), mu = min(Y), R = Y∖{2}, k = #2s, minR = min(R), par(s) = 2 if s 偶 else 0。

- ones: 1
- m1 [m]: r∈{1,3} → 0; m=3 ∧ r>=8 → 0; 他 1
- p2 (j 個の 2): r∈{1,2,3} → 0; j=2 ∧ r>=7 → 0; 他 1
- p3: r=3 → 0; 他 1
- mu5 (min>=5): r∈{1,3} → 0; 他 1
- mu4 (min=4): r=0: 全部品 4 → 0, 他 par(s); r=1: par(s); r=2: 1; r=3: 0; r>=4: 1
- mu3n1 (3 が 1 個): r=0: 4∈Y → par(s), 他 0; r=3: 0; 他 1
- mu3R (3 が >=2 個): r=0: 非 3 部分が [5] or [4,4] → par(s), 他 1; r=3: 0; 他 1
- mu2 (min=2): r=0: k=1 → (minR=3: 1, minR=4: par(s), minR>=5: 0), k>=2 → 1;
  r=1: k=1 → 1, R=[4] → 1, R=[3,3] → 1, 他 par(s); r=2,3: par(s); r>=4: 1

大域構造: r>=4 → 1 がほぼ全域 (例外は m1 {3,1^r} r>=8 と p2 {2,2,1^r} r>=7 のみ)。
D10 法則 (K3593) にあった mu2 の (σ,j,minR) 3-ベクトル表は D9 では k と minR
のみに崩壊し、はるかに単純。

## 検証 (すべて engine pin 865b2f71 against)

1. census s=11..30: 28,490 族 bad=0 (census_def1d9.js, output/census_check.txt)
2. OOS s=31..34: 37,644 族 bad=0 (oos_def1d9.js per-s, output/oos_check.txt)
3. V3'' 電池 (verify_v3d9.js): OFF0-D9 = mex{off0d8claim A子, engine B子
   (OFF0-D7 = H(s,X,s-7) は d7claim k>=1 則の適用範囲外で未整備),
   1^def1d9claim C子} が s=12..30 全 28,434 族で engine H(s,X,s-9) とも
   既存 off0d9claim とも 0 不一致 (output/verify_v3d9.txt)。
   → OFF0-D9 還元の C子が claim 化。B子が最後の engine 依存。
4. TAMPER 7 摂動すべて検出 (1/1/5/116/2/10/320 bad, output/tamper.txt)
5. 独立 Python xcheck (生再帰 Hraw + 法則の独立ポート, xcheck_def1d9.py):
   s=11..30 全 28,490 族 0 bad (output/xcheck.txt)

## Status

CLAIM (機械検証済み経験則), NOT a theorem。エンベロープ s<=34 (s>=35 は OOM)。
11x11 空盤 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch;
WIN/LOSS adjudication is the chain owner's exclusive right;
check.py/build.py 未実行 (scheduled task, PC 到達不可)。

## Files

- engine.js (pin 865b2f71, K3593 キットと同一)
- claims_def1d9.js — 法則 (def1d9claim)
- census_def1d9.js — census 生成 (s=11..SMAX)
- oos_def1d9.js — 単一 s の OOS 検査 (メモリ安全)
- verify_v3d9.js — V3'' 電池
- tamper_def1d9.js — TAMPER 陰性対照
- xcheck_def1d9.py — 独立 Python 検証
- output/ — 上記 5 電池の実行証拠
- MANIFEST-sha256

## Next

- OFF0-D7 (H(s,X,s-7)) 法則化 → OFF0-D9 還元の完全 claim-only 化
  (d7claim は k>=1 スライス則で k=0 は 2,635/7,337 bad の適用範囲外)
- DEF1-D8 / DEF1-D7 / DEF2-D9 法則化 → DEF1-D9 自身の縦還元
