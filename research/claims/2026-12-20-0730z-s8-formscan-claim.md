# 2026-12-20 0730z claim (task 11): s=8 both-window universal form-sign scan (fast lane s11)

## Status: CLOSED

## Scope

K2705 (S12-EP+-FORMSCAN) の次段階。formscan 系列 (K2697/K2698 s=10、
K2703/K2705 s=12) を k-ladder を**下方向**に拡張し、s=8 (k=5, NA=11,
264 形式) 両窓
(ep-: t ∈ (cot(pi/16), cot(pi/17))、ep+: t ∈ (cot(pi/15), cot(pi/16)))
の全 264 原子線形候補形式について、box_q0 (ep-: +g2+g10、ep+:
+f10+g10、K2685 定理 QG) との差の開窓上符号構造を Sturm / BigInt
exact で全称確定。

1. **K2704 反証可能予言の検証 (s=8)**: m16 = minpoly of cot(pi/16) =
   t^4−4t^3−6t^2+4t+1 (little-endian [1,4,−6,−4,1]) の整除 8 形式が
   9 形式縮退族 − 各窓 box と一致するか。extras (9 族以外の縮退形式)
   の有無 = K2704 の網羅性の s=8 での直接テスト。
2. **GEN-2GS 予想の検証 (s=8)**: ep+ 窓で +2g8 が条件付き (低 t 側
   below)、ep- 窓で +2f8 が条件付き (高 t 側 below) か。
   (s=10: +2g10/+2f10、s=12: +2g12/+2f12 で支持済み)
3. **K2693/K2694 達成データとの突合**: ep- always 15 形式 + 条件付き
   2 本 (candA=+g4+f6 t1 ∈ (5174450414008540,5174450414008541)·10^-15、
   crossF=+f8+1 t3 ∈ (5235481030174335,5235481030174336)·10^-15、
   ともに高 t 側 below)、ep+ always 11 形式 (crossing は box と無関係)。
   exact 1e-12 bracket が 1e-15 bracket を包含すること。
4. spot 数の独立突合: B<=40 で ep- 166 個・ep+ 150 個 (K2693/K2694
   enum と一致するか)。
5. 有理一致排除・決定性 2 回。

K2706 (kind: proposition, status: proved 想定) として出版予定。
K2685 (QG)・K2701 (GEN-K-ATOMID)・K2704 (GEN-K-ATT0)・K2693/K2694
(s=8 rank) に依存。

## Epistemic status

- [PROVED] as machine-verified universal statement over the 264-form
  universe × both windows (K2697/K2698/K2703/K2705 と同型)。
- 11x11 空盤は UNKNOWN (不変)。verdicts 不消費。
- check.py/build.py は repo checkout なしのため未実施 (慣例開示)。

## Outcome (published as K2706)

出版: K2706 (research/knowledge/items/K2706-s8-formscan.md) +
kit (research/experiments/s8-formscan-0730z-20261220/) + log
(research/log/2026-12-20-s8-formscan-0730z.md)。両スクリプト
allOK=true、決定性 2 回 byte 一致 (timestamp 除く)。

1. **K2704 予言: s=8 両窓で完全的中** (missing 0・extras 0)。
   ep− は at-t0 = cot(π/16) に 8 形式 (9 族 − +g2+g10)、
   at-t2 = cot(π/17) に 0。ep+ は at-t2 = cot(π/16) に 8 形式
   (9 族 − +f10+g10)、at-t0 = cot(π/15) に 0。s=8/10/12 両窓 6/6。
2. **GEN-2GS: ep− 半分は s=8 で支持** (+2f8 条件付き・高 t 側 below、
   ∈ (5173368361048, 5173368361051)·10⁻¹²)。**ep+ 半分は s=8 で
   反証**: +2g8 は never-below (開窓内交差なし)。一般偶数 s の主張は
   偽、残存形は「s ≥ 10」への制限。ep+ の実際の条件付きは +f6+f8
   (∈ (4713122332701, 4713122332704)·10⁻¹²、高 t 側 below、新規・
   k-ladder 平行なし)。
3. **K2693/K2694 突合: 全 PASS**。ep− always 15 ⊆ always 231、
   candA/crossF は universal scan でも条件付きで 1e-15 bracket を
   1e-12 bracket が包含。ep+ always 11 ⊆ always 225 (K2694 表記
   '-g10+g6'/'-g10+f10' は正規名 +g6−g10/+f10−g10 と同一形式)、
   条件付き候補 0 本と整合。
4. **spot 数: 完全一致** (ep− 166、ep+ 150)。264×166 = 43,824・
   264×150 = 39,600 個の exact 符号が分類予測と全一致。
5. **有理一致排除**: below-somewhere 234 (ep−)・226 (ep+) 形式の
   全ペア 27,261 + 25,425 で開窓内有理一致 0。全 263×2 形式とも
   開窓内有理根なし。

派生: +2f8 (ep−)・+f6+f8 (ep+) は K2693/K2694 の達成 below-set に
現れない ⟹ 未達成 (ep+ の達成 below-set は always 11 + box で完結)。

## Notes

- 0730z task 10 (K2705) の直接の継続 (同セッション)。
- 並走: 0740z 以降のセッションはこの claim を見たら s=8 formscan を
  skip すること。s=12 certify (別 claim OPEN) は無関係。
