---
id: K2595
title: "倍加写像の計量双対（45°回転サンドイッチ）: 像類の ncut5 は源類の回転スパン ρ* で決まり (ncut5Src+1)/2 ≤ ncut5Img ≤ ncut5Src が全類で成立（手証明）・first(2k) は first(k) と (first(k)+1)/2 の間（帯不等式・17/17機械確認）・遺承則「源で敗北した類の像が勝つ」の機構は軸スパン s* と回転スパン ρ* の不一致・収縮 ncut5Img ≤ ncut5Src を観察から定理へ昇格"
kind: proposition
status: proved
topics:
- doubling
- class-invariant
- ncut5
- metric-duality
- loophole
- number-theory
aliases:
- doubling metric duality: the image class point set is T/2 with T = {(x-y, x+y)}; for every 5-subset span <= rotspan <= 2 span, giving the sandwich (ncut5Src+1)/2 <= ncut5Img <= ncut5Src with equality conditions (corner-type preserves, axis-aligned halves); contraction ncut5Img <= ncut5Src is now a proved universal lemma (upgrades K2579/K2580 observations); band inequality (first(k)+1)/2 <= first(2k) <= first(k) given oddHit={} (machine-verified for 17 targets; M'=0 mod 4 classes are never primitive at 2k by a one-line proof); the inheritance-rule mechanism: first(2k) is governed by the rotated span rho* of source classes, not the axis span s*, so the source argmin class's image can lose (89->178: s*=178 rho*=214 beats achiever s*=171 rho*=254; 81->162 and 97->194 analogous; 83->166 same type); winner coverage 17/17 and identity ncut5Img-1 = rho*/2 brute-verified 140/140
relations:
- type: extends
  target: K2580
  note: 収縮方向（ncut5Img ≤ ncut5Src）を全類の補題として手証明（観察・12 測定値から昇格）。M* の像構造の理論的基盤を提供
- type: related
  target: K2594
  note: 162・178・194 の遺承則新実例の機構を解明（勝者 = ρ* 最小類・源 argmin 類は比率 ρ*/s* ≈ 1.46-1.55 で敗北・勝者類は 1.13-1.20）
- type: related
  target: K2579
  note: 遺承則精緻化（∃類達成 ⟺ 2L 非loophole）の理論的説明: first(2k) = min over 源類 of (ρ*/2+1) であり ρ* は s* から決まらない。83→166 の第3類像勝利も同機構
- type: related
  target: K2563
  note: 倍加類全単射の上に計量の振る舞いを定式化。M′ ≡ 0 mod 4 の類の非原始性（一行証明）で像の v₂=1 を説明
- type: related
  target: K2575
  note: first 表の倍加対（k, 2k）17 組全てで帯不等式 (first(k)+1)/2 ≤ first(2k) ≤ first(k) を機械確認
artifacts:
- path: research/experiments/band8-duality-1800z-20261217/README.md
  role: proof
  note: 補題の証明・系3件・機構の定量表・検証結果・エピステミック状態
- path: research/experiments/band8-duality-1800z-20261217/scripts/duality_check.py
  role: verifier
  note: A サンドイッチ 140/140・B 恒等式（独立ブルートフォース）140/140・C 帯不等式 17/17・D ウィナー被覆 17/17
- path: research/experiments/band8-duality-1800z-20261217/outputs/out-duality.json
  role: data
  note: 全 140 類の (ncut5Src, ncut5Img, s*, ρ*, 比率) と帯不等式 17 組
- path: research/experiments/band8-duality-1800z-20261217/scripts/odd_hit_search.py
  role: verifier
  note: oddHit 非普遍性の反例探索（Q=4・Q≡2 mod 4 の最初の反例と Q=4 センサス）
- path: research/experiments/band8-duality-1800z-20261217/outputs/out-oddhit.json
  role: data
  note: 反例 2 件（ncut5 つき）と Q=4 センサス 230 件
- path: research/experiments/band8-duality-1800z-20261217/MANIFEST-sha256
  role: manifest
  note: 全 6 ファイルの SHA-256
scope: 補題（s* ≤ ρ* ≤ 2s*）・サンドイッチ・収縮系・等号条件・M′≡0 mod 4 非原始は手証明済み全称命題（任意の奇数 M・奇数 k の原始類に適用可）。帯不等式の first(2k) への適用は oddHit={}（17 ターゲットで Node 全パリティ計数により機械確認）が前提の条件付き全称。ウィナー被覆 17/17・比率分布 [1.131, 1.675]・「2L loophole ⟺ ρ*-argmin が minM 超え」は有限観察。oddHit={} は定理ではない（反例: M′=325@Q=4・ncut5=9・M′=4225@Q=6・ncut5=19・いずれも原始サイズ6類・Q=4 では奇数 M′<20000 の230件が admissible 類を持つ）
---
# 本文

## 補題（手証明・全称）

源類（分母 k・奇数 M）の点集合を P、倍加倍像 C → (1+i)C/2 の像類
（分母 2k・M′=2M）の点集合は T/2（T = {(x−y, x+y) : (x,y) ∈ P}）。
任意の 5 点部分集合 S に span(S) = max(Δx, Δy)、
rotspan(S) = max(Δ(x−y), Δ(x+y)) とおくと:

1. Δ(x−y) + Δ(x+y) ≥ 2Δx（Δx 実現対と |a−d|+|a+d| ≥ 2|a|）
   ⟹ rotspan(S) ≥ span(S)。Δy も同様。
2. Δ(x−y) ≤ Δx + Δy ≤ 2 span(S)。
3. min を取り s* ≤ ρ* ≤ 2s*。像類の ncut5 は ncut5Img = ρ*/2 + 1
   （部分集合の全単射対応・像 span = rotspan/2）。

**系1（サンドイッチ）**: (ncut5Src+1)/2 ≤ ncut5Img ≤ ncut5Src。
等号: 上側は角型（Δx=Δy=s* の最適5点）・下側は軸整列型（Δ 片方が 0）。

**系2（収縮・全称）**: ncut5Img ≤ ncut5Src。K2579 の 12 測定値・
K2580 の収縮方向を有限観察から全称定理へ昇格。

**系3（帯不等式）**: first₂(k)（源 admissible 類の像の ncut5 最小）は
(first(k)+1)/2 ≤ first₂(k) ≤ first(k)。oddHit(2k) = {} なら
first(2k) = first₂(k)。M′ ≡ 0 mod 4 は a,b 偶 ⟹ gcd ≥ 2 で非原始
（全称）なので、奇数 M′ が排除されれば適用可。

## 機構（遺承則の解明・有限観察）

first(2k) を決める源類の量は ρ*（回転スパン）であり s*（軸スパン）ではない。
比率 ρ*/s* ∈ [1,2] は類ごとに異なる:

| 対象 | 勝者源類 (s*, ρ*, 比) | 敗者源類 (s*, ρ*, 比) |
|---|---|---|
| 89→178 | 179類: (178, 214, 1.202) → 108 | 達成類 172: (171, 254, 1.485) → 128 |
| 81→162 | 233類: (232, 276, 1.190) → 139 | argmin 224: (223, 326, 1.462) → 164 |
| 97→194 | 199類: (198, 224, 1.131) → 113 | argmin 162: (161, 250, 1.553) → 126 |

源の argmin 類（s* 最小）は比率が大きい（対角型）ほど像で敗北し、
s* が大きくても軸整列型（比率小）の類の像が勝つ。83→166（K2579）も同型。
**2L loophole ⟺ ρ*-argmin 類が minM(k) より大きい源 M にある。**

## 検証

- A: 140/140 類でサンドイッチ成立（17 奇数源 minM 類 + キャリア源
  89311625・65605465・92256025・43995701）。
- B: ncut5Img − 1 = ρ*/2 を独立ブルートフォース（C(m,5) 全列挙・
  回転座標直接計算）で 140/140、ρ* 偶数性も 140/140。
- C: 帯不等式 17/17（first 値は K2575/K2594 出版値）。
- D: ウィナー被覆 17/17（first(2k) = 走査源類の像の ncut5 最小）。
- 比率分布: 140 類で [1.131, 1.675]、端点 1・2 の実現なし。

## 反例（oddHit の非普遍性・有限確定）

奇数 M′ の admissible 類は偶分母に存在しうる: M′=325・Q=4・rho=(2,3)・
サイズ6・原始・ncut5=9。Q≡2 mod 4 では M′=4225・Q=6・rho=(3,2)・サイズ6・
原始・ncut5=19。Q=4 では奇数 M′<20000 の 230 件が admissible 類を持つ。
よって帯不等式の first(2k) への適用条件 oddHit(2k)={} は外せない
（17 ターゲットでは cap 内で Node 全パリティ計数により機械保証済み）。

## エピステミック状態

補題・系1〜3（M′≡0 mod 4 部分は無条件・帯不等式の適用は oddHit={} 前提）
は手証明済み。D・比率分布は有限観察。11×11 空盤は UNKNOWN 不変・
verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）。
