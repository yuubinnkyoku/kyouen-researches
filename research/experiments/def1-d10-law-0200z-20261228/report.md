# DEF1-D10 法則 (deficit-1 D10 点) + OFF0-D10 REDUCTION 完全 claim-only 化 (0200z fast lane)

K3592 (OFF0-D10 REDUCTION closure) の未解決1 = K3590 の未解決3「C子
(deficit-1 D10 点 H(s-1,X,s-11)) の法則化」を本キットで完了した。
kappa=1 residual game H(R;X;z) において、DEF1-D10 点 (s=sum(X)>=11,
値 H(s-1,X,s-11)) の完全クラス法則 claims_def1.js を抽出し、
OFF0-D10 還元の最後の engine 依存を置換した。

## 成果

1. **DEF1-D10 完全クラス法則 (def1d10claim)**: 分類は OFF0-D10 と同じ
   (r=#1s, Y=X∖1s, mu=min(Y), R=Y∖最小値クラス)。r>=5 は par(s)
   (例外: m1 m=2/m=4, p2 j=3, mu2a [3,2] r>=6→1)。r=1..4 は
   ほぼ par/0/1/0 型。r=0 はクラスごとに構造則:
   - mu4: n4=1→1, R=[5]→1, R=[]∧n4=3→1, 他 par(s)
   - mu3n1 (Y=[R,3]): min(R)>=5→1, R∈{[4,4],[5,4]}→1, 他 par(s)
   - mu3R: R∈{[5,4],[4,4,4],[6]}→par(s), R=[5]∧n3=2→1, 他 0
     (tight-R 3族形の par(s) 一致は n3 パリティが s パリティと
     1:1 同期するため。K3592 の tight-R 定式化と整合)
   - mu5: (s偶 ∧ 5∈Y)→2, 他 0
   - mu2 系 r<3: (σ=sum(R) 偶奇, j, min(R)) 表 + 特別R
     ([3]:011, [4]:012, [5]:020, [3,3]:012, [4,3]:020 (j>=2),
     [5,4]:101 (j=1), [3,3,3]:020 (j>=2))
   - 例外の mu3R r=1 R=[4]→0 仮説は OOS s=32 (n3=9, par と分離)
   で adjudicate 済み。
2. **V3' 完全 claim-only 化**: off0d10(s,X) = mex{ off0d9claim(s-1,Y)
   A子, off0d8claim(s-1,Z) B子, 1^def1d10claim(s,X) C子 } を
   s=11..30 全 28,490 族で検証: engine H(s,X,s-10) とも既存
   off0d10claim とも 0 不一致。K3592 V3 の engine 依存 (C子) が
   解消され、OFF0-D10 還元は 3 claim のみで閉じた。

## 検証状態 (すべて engine-direct, fail-closed)

- census: s=11..30 全 28,490 族 bad=0 (output/oos_def1_11_30.out,
  per-s プロセス, --max-old-space-size=2048)。
- OOS: s=31..34 全 37,644 族 bad=0 (output/oos_def1_31_34.out)。
  r=0 行は各 R にちょうど1つの s でしか現れないため、OOS は全て
  新規 (n4, R)・新規 R への一般化検証になっている (例: mu4 n4=7
  R=[5] s=33→1, mu3n1 min(R)>=5 の新規 R 群, mu3R r=1 R=[4] n3=9)。
- V3' 電池: s=11..30 全 28,490 族, badEngine=0 badClaim=0
  (output/v3prime_11_30.out)。A子は off0d9claim (K3588, s<=30 検証),
  B子は off0d8claim (K3579 以前, s<=30 検証) — すべて検証済み
  エンベロープ内の再構成。
- TAMPER: 7種の単一分岐摂動が全検出 det=213/254/304/317/20/5/4
  (output/tamper.out, engine-direct census)。
- 独立 Python xcheck (生再帰 H + 法則の独立ポート, ショートカット
  なし): s=11..30 全 28,490 チェック 0 bad (output/xcheck_def1.out)。

計: DEF1-D10 法則は s=11..34 全 66,134 族で engine 検証済み
(census 28,490 + OOS 37,644)。

## 制約・未解決

- DEF1-D10 の A子は DEF1-D9 点 (surplus-1, offset -9), C子は
  DEF2-D10 点であり、いずれも既存 claim では被覆されないため、
  本法則は経験的抽出 (census→fit→OOS) による。再帰的ショートカット
  は今後の DEF1-D9 / DEF2-D10 法則化で開く可能性がある。
- 主張エンベロープ: s<=34 engine 検証。s>=35 は OOM (per-s 2048MB)。
  全称定理ではなく機械検証済み予想。
- D10-SLICE (k>=2) 法則は未抽出のまま (K3592 未解決2)。

11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending
scratch; WIN/LOSS adjudication is the chain owner's exclusive right;
check.py/build.py 未実行 (scheduled task、PC 到達不可)。
