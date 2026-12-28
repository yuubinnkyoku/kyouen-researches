# OFF0-D7 law kit (0200z fast lane, 2026-12-28)

OFF0-D7 点 H(s, X, s-7) (sum(X)=s, s>=1, kappa=1) の完全クラス法則。
K3594 (DEF1-D9) で V3'' 電池の B子として残っていた最後の engine 依存
(H(s-1, B(X), s-8) = OFF0-D7 点) を claim 化し、OFF0-D9 還元を完全
claim-only にする。

## 法則 (claims_off0d7.js / xcheck_off0d7.py docstring 参照)

分類: r = #1s, Y = X∖1s (降順), mu = min(Y), R = Y∖{2}, k = #2s,
minR = min(R), cP(s) = 2 if s 奇 else 0 (D9 の par(s) と逆符号)。

- ones: s∈{1,3} → 1; 他 0
- r>=3 (一様テール): {3,1^3} 系 (Y=[2],r=3), Y=[3], Y=[2,2] → 1;
  他 cP(s)。r>=3 では m=2 (r=3 のみ), m=3, p2 j=2 を除き全クラスが
  値 cP(s) に崩壊する (r 偶奇による分岐なし)。
- m1 [m]: m=2: r<=3 → r%2 (r>=4 は cP(s)); m=4: r<=1 → r%2;
  m=6: r=0 → 0; 一般則: r∈{0,2} → 1, r=1 → 0 (r>=3 はテール)
- p2 (j 個の 2): r=0: j∈{2,3} → 0, 他 1; r∈{1,2} → 1
- p3 (j 個の 3): r=0 → 0; r=1: j=2 → 0, 他 cP(s); r=2 → 1
- mu4, mu5 (同一則): r∈{0,2} → 1; r=1 → 0
- mu3n1, mu3R (同一則): r=2 → 1; r∈{0,1} → cP(s)
- mu2 (min=2): r=2 → 1;
  r=1: {3,2,1},{4,2,1} → cP(s), 他 1;
  r=0: mu2a [m,k]: m=4 → 0 (全 k), k=1∧m>=5 → 0, m=3∧k=2 → 0, 他 1;
       mu2ab [a,b,k]: R=[3,3] → 0 (全 k), k=1: b=3 → cP(s), b>=4 → 0,
       k>=2 → 1;
       mu2R3: k=1: minR=3 → cP(s), minR>=4 → 0; k>=2 → 1

mu4 と mu5、mu3n1 と mu3R がそれぞれ同一則に融合する点が D9/D10 との
顕著な差分。r>=3 テールは「例外 3 族 → 1、他 cP(s)」の単純形。

## 検証 (すべて engine pin 865b2f71 against)

1. census s=1..24: 7,337 族 bad=0 (census_off0d7.js + check,
   output/census_check.txt)
2. OOS s=25..30: 21,291 族 bad=0 (oos_off0d7.js per-s, output/oos_check.txt)
3. V3''' 電池 (verify_v3d9full.js): OFF0-D9 = mex{off0d8claim A子,
   off0d7claim B子 (NEW), 1^def1d9claim C子} の完全 claim-only 再構成が
   s=12..30 全 28,434 族で engine H(s,X,s-9) とも既存 off0d9claim とも
   0 不一致 (output/verify_v3d9full.txt)。
   → OFF0-D9 還元から engine 依存が完全消滅。B子 envelope s<=29 (呼び出し
   S-1<=29), A子 off0d8claim envelope s<=30, C子 def1d9claim envelope
   s<=34 内で整合。
4. TAMPER 7 摂動すべて検出 (24/1/19/11/94/715/10 bad, output/tamper.txt)
5. 独立 Python xcheck (生再帰 Hraw + 法則の独立ポート, xcheck_off0d7.py):
   s=1..30 全 28,628 族 0 bad (output/xcheck.txt)

## Status

CLAIM (機械検証済み経験則), NOT a theorem。エンベロープ s<=30
(census+OOS+独立 xcheck で s=1..30 全族一致)。

## ファイル

- engine.js (pin 865b2f71, K3593/K3594 キットと同一)
- claims_off0d7.js: 法則 (off0d7claim, cP)
- census_off0d7.js: センサス生成 (s=1..SMAX)
- oos_off0d7.js: 単一 s OOS 検証
- verify_v3d9full.js: V3''' 完全 claim-only 電池
- tamper_off0d7.js: TAMPER 7 摂動
- xcheck_off0d7.py: 独立 Python 検証
- output/: 上記 5 件の実行結果
