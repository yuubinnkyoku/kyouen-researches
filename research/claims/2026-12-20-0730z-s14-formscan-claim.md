# 2026-12-20 0730z claim (task 12): s=14 both-window universal form-sign scan (fast lane s11)

## Status: OPEN

## Scope

K2706 (S8-FORMSCAN) の直接継続。formscan 系列 (K2697/K2698 s=10、
K2703/K2705 s=12、K2706 s=8) を k-ladder を**上方向**に拡張し、
s=14 (k=8, NA=17, 612 形式 = 単原子 17×{±1,±2} 68 + 2 原子
C(17,2)×4 544) 両窓
(ep-: t ∈ (cot(pi/28), cot(pi/29))、box_q0 = +g2+g16、
ep+: t ∈ (cot(pi/27), cot(pi/28))、box_q0 = +f16+g16、
ともに K2685 定理 QG) の全 612 原子線形候補形式について、box_q0 との
差の開窓上符号構造を Sturm / BigInt exact で全称確定。

1. **K2704 反証可能予言の検証 (s=14)**: m28 = minpoly of cot(pi/28)、
   次数 phi(28)/2 = 6 (閉形式 x^6−8x^5−13x^4+48x^3−13x^2−8x+1、
   cot(7θ)=1 の 7 倍角公式から導出、検証は bootstrap で実施)。
   m28 整除 8 形式が 9 形式縮退族 − 各窓 box と一致するか
   (s=8/10/12 両窓 6/6 で支持済み、s=14 で初めて次数 6 の minpoly)。
2. **GEN-2GS ep+ 残存形の検証 (s=14)**: K2706 で ep+ 半分
   (+2·g_s 条件付き・低 t 側 below) は s=8 で反証済み。残存形
   「s >= 10 で +2·g_s が条件付き」の s=14 テスト (+2g14)。
   ep- 半分 (+2·f_s 条件付き・高 t 側 below) は s=14 でも検証
   (+2f14、s=8/10/12 で 3/3 支持)。
3. spot 突合: B<=40 spot を Sturm 厳密列挙し 612×N の exact 符号を
   分類予測と照合。s=14 の prescan/rank scan は未出版のため
   外部 anchor なし (spot 列挙は自己 anchor、K2704 予言が外部 anchor)。
4. 有理一致排除・決定性 2 回。

K2707 (kind: proposition, status: proved 想定) として出版予定。
K2685 (QG)・K2701 (GEN-K-ATOMID)・K2704 (GEN-K-ATT0) に依存。

## Epistemic status (planned)

- [PROVED] as machine-verified universal statement over the 612-form
  universe × both windows (K2697/K2698/K2703/K2705/K2706 と同型)。
- 11x11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## Notes

- 0730z task 11 (K2706) の直接の継続 (同セッション)。
- 並走: 0740z 以降のセッションはこの claim を見たら s=14 formscan を
  skip すること。s=12 certify (別 claim OPEN) は無関係。
