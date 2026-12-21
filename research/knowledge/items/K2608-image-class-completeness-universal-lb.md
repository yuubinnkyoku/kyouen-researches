---
id: K2608
title: "像類の完全性（定理D）と普遍下界（系D1）: 像類は (2M/g², 2q0/g, ρ'/g) の完全原始類（g = gcd(ρ', 2q0)）であり ncut5(像類) ≥ first(2q0/g) が K2554 同一性定理から全称導出される — K2606 の「可容像部分 nD ≥ first(2q0)」（24,960・有限観察）は g=1 の場合として全称定理に昇格・下界側機構は閉じた + 補題G（原始ソースで g=1 ⟺ M 奇・v₂=1 ⟹ g=2 ちょうど・非原始では g=3,5,6,7,… も出現）+ halving dictionary（v₂=1 類の像は同一パラメータ q0 の奇数 M/2 類）+ 奇数q0 で像は単一類（v₂=1・M 奇とも一行証明・K2563 L2 の別証明）+ tight 148 個（偶数側 36 は全て v₂=1・4|q0 のみ・ソース非winner、奇数側 112 = 倍加 winner 72 + halving 対応 40）+ 追記0250z: Theorem H（halving fiber・前像写像のファイバー分解 {C, C+(q0/2,q0/2)}・|S(C)|=|C|+|C′|・像2パート=ファイバーのrepr持有類）+ Proposition T（tight ⟺ odd first達成者ファイバー・センサス36=36・tight分布は達成者パターンから導出）+ winner parity 拡張（両族あり12/12・q0=30 が2mod4の新例外・q0=46 winner 791282 はケース3反例Mと同一値）"
kind: theorem
status: proved
topics:
- doubling
- image-completeness
- first-appearance
- number-theory
- v2-adic
- halving-dictionary
aliases:
- Theorem D (image-class completeness, hand proof, universal over ALL classes with v2(M) <= 1, any q0 >= 2, primitive or not): (i) reps(2M) = (1+i)*reps(M) is a bijection (M odd => image coords both odd; v2(M)=1 => both even); (ii) pullback (PB): every image rep (1+i)z of a class rep lands in one of the TWO residues rho0' = -(1+i)w0 mod 2q0 (part C0, Px-Py even) and rho1' = rho0' + (q0,q0) (part C1), and conversely every rep of 2M in one of these residues is (1+i)z with z = rho mod q0 (the two image residues are fed ONLY by reps of the source class); (iii) the image class (all reps of 2M in residue rho' mod 2q0) is EXACTLY the complete primitive class of (2M/g^2, 2q0/g, rho'/g) with g = gcd(rhox', rhoy', 2q0), with EXACT point-set equality (no translation: (u/g + w'')/(2q0/g) = (u + w')/(2q0) since g*w'' = w'); g^2 | 2M automatic
- Lemma G (primitive sources): g = 1 iff M odd, g = 2 exactly for v2(M) = 1. Odd prime p | g forces p | w0 (contradicting primitivity); 4 | g excluded by the mod-4 evaluation at v2=1. For NON-primitive sources g is arbitrary (machine: g in {3,5,6,7,9,10,11,13,14,15,18,22,26,30} observed), so "g=1 iff M odd" characterizes primitivity of the source class
- halving dictionary (v2 = 1): the image class is the complete primitive class of (M/2, q0, rho'/2) — an ODD class at the SAME parameter q0 (M/2 odd); the (1+i)/2 similarity identifies the v2=1 family at q0 with the odd family at q0. At ODD q0 neither family splits (one-line proof: class rep differences are q0*s with s component-parities equal — both even or both odd — so the (1+i)-shift is 0 mod 2q0; for v2=1 s is both even, for odd M z-z' has equal-parity components); this re-proves K2563's L2 by a different route
- Corollary D1 (universal lower bound, holds for non-primitive sources too): for every image class with >= 5 points, ncut5(image class) >= first(2q0/g). Proof: the image class is a complete primitive class whose circle has reduced center denominator exactly 2q0/g (K2606 primitivity lemma), so ncut5 >= ncut*(2q0/g) = first(2q0/g) (K2554 identity). With L3p: ndiagMin(part) >= 2*(first(2q0/g) - 1) universally
- consequence 1: K2606's census observation "every admissible image part has nD >= first(2q0)" (24,960/24,960, posed as the open lower-bound-side mechanism) is the g=1 case of D1 — a UNIVERSAL THEOREM, not an empirical law; the census was a consistency check of the certified first table
- consequence 2 (new prediction, machine-verified): v2=1 sources give nD >= first(q0) (g=2) — 51,916 (even q0) + 56,044 (odd q0) admissible image parts, 0 violations; via the halving dictionary this is just "the image is a primitive class at q0"
- consequence 3 (program): the even-side doubling dichotomy first(2k) > first(k) can be attacked neither via the L4 upper-bound route (dead: K2606's 58 case-2 counterexamples) nor via images undercutting first(2k) (impossible by D1); the remaining route is direct two-sided evaluation of ncut*(2k); the v2 winner pattern mechanism (k = 2 mod 4 => v2=1 winners 7/7) remains open, with the halving dictionary as a new structural tool (statements about odd classes at q0 translate to v2=1 classes at q0)
- tight cases (finite observation, all 148 recorded in outputs): even-q0 36 = ALL v2=1 sources (g=2) whose image is the odd winner class at the same q0, only at q0 with 4|q0 ({4,8,12,16,20,24}), source NEVER a winner (0/36); smallest q0=4, M=650=2*325 => image = (325,4) class with nD = 9 = first(4), source ncut5 = 13. Odd-q0 112 = 72 odd-M (g=1) doubling winners (image achieves first(2q0); smallest q0=3, M=325 => nD = 9 = first(6); 20 of them have the source itself achieving first(q0)) + 40 v2=1 (g=2) halving counterparts (q0=3, M=650 => image = (325,3) class with nD = 12 = first(3)). Candidate mechanism for K2575's "winning M = 2*witnessM(q0) at q0 = 2 mod 4 (16/25)": the v2=1 class at 2M' has image = the odd winner at M'; why the SOURCE itself attains first(q0) at q0 = 2 mod 4 remains open (no tight case at q0 = 2 mod 4 in the M <= 1e6 census)
- Theorem H (halving fiber, hand proof, universal; 0250z kit): class-level sharpening of the halving dictionary — for even q0 >= 4 and odd M, every primitive odd class C = (M, q0, rho") has a preimage S(C) = (2M, q0, (1-i)rho" mod q0), a primitive v2=1 class; S(C1) = S(C2) iff rho2 = rho1 or rho1 + (q0/2, q0/2) (kernel of rho -> (1-i)rho mod q0 is exactly {(0,0), (q0/2, q0/2)}), so the class map factors through fibers {C, C' = C + (q0/2, q0/2)} of size <= 2; rep identity |S(C)| = |C| + |C'| (w -> (1-i)w is a bijection from fiber reps to source reps); the two image parts of S(C) are exactly the fiber classes that have reps (part 2rho" = C, part 2rho" + (q0,q0) = C', point-set equal; part 2 empty iff C' has no reps). Proposition T: S(C) is tight iff some class in its fiber achieves first(q0); census: 36 tight = 36 odd achiever classes (M' <= 5e5), all achiever fibers singleton, per-q0 and per-M' exact match — the 4|q0-only tight distribution is DERIVED from the winner-parity achiever pattern
- winner parity extension (finite observation, M <= 1e6, even q0 4..64; 0250z kit): where both families have census classes the winner parity pattern holds 12/12; the achiever pattern is stronger: at 4|q0 (4..32) first-achievers are odd-only, at q0 = 2 mod 4 (6..46) v2-only; NEW EXCEPTION q0=30 (2 mod 4): odd achiever M=811801 attains first(30)=61 and NO v2=1 class at all exists in the census — first finite counterexample to extending "2 mod 4 => v2 carries first" beyond K2606's k=60..88 witness range; q0=46's v2 winner 791282 = 2*629^2 coincides with one of K2606's 16 case-3 counterexample M values
relations:
- type: resolves
  target: K2606
  note: K2606 の次課題「なぜ可容像部分はすべて ncut5(D) ≥ first(2q0) を満つのか」（24,960/24,960・有限観察・下界側機構の本命）を全称定理の系として解決。E2/L3p の全称化を像類の完全性へ強め、v₂=1 側の新予言（nD ≥ first(q0)）を追加して 394,040 類で機械検証
- type: uses
  target: K2554
  note: 系D1 の鍵入力: 同一性定理 first(q0) = ncut*(q0)（全称・両方向初等証明済み）と認証 first 表 q0 ≤ 80。像類は ncut* の定義する族（簡約分母ちょうど 2q0/g の円）の完全類なので最小値を割れない
- type: uses
  target: K2606
  note: 補題「原始性 ⟺ 中心の点分母 = q0」（定理A の鍵補題）で像類の簡約分母を確定。E2 像原始性は補題G の M 奇数の場合、L3p は系D1 と結合して ndiagMin(part) ≥ 2(first(2q0/g)−1) に
- type: extends
  target: K2563
  note: 0530z L2（奇数q0 で像は単一原始類）を全 q0 偶奇・全 M 偶奇（v₂ ≤ 1）に一般化し、像類の完全性を reps(2M/g²) からの独立再構成で機械検証。奇数q0 非分裂の一行証明（s 成分偶奇相等）は L2 の別証明。奇数q0 グリッドの smallScan アンカー 1,124 類は 0530z キットと完全一致
- type: related
  target: K2575
  note: 「勝利M = 2·witnessM(q0) 16/25（q0 ≡ 2 mod 4）」の構造的候補機構（halving dictionary: v₂=1 類 at 2M′ ⟺ 奇数類 at M′・同一 q0）。tight センサスは q0 ≡ 0 mod 4 では「像 = 奇数 winner・ソース非winner」・q0 ≡ 2 mod 4 では tight なし（M ≤ 1e6）を示し、ソース自身が勝つ機構は open
- type: related
  target: K2598
  note: v₂ 2→3 像遮断（E1 像）と v₂=1 非分裂の一行証明が対応。halving dictionary は K2598 の 2+3 分裂（偶数q0）の対偶構造を与える
artifacts:
- path: research/experiments/image-lb-universal-0240z-20261218/scripts/verify_image_lb.js
  role: verifier
  note: 主検証器。フルグリッド 394,040 類（偶数q0 212,108 + 奇数q0 181,932）で PB・全単射・補題G・完全性（reps(2M/g²) 独立再構成・点集合完全一致）・halving・E2 点集合（v₂=1 側は新規）・分裂・L3p・LB を検査。すべて 0 失敗
- path: research/experiments/image-lb-universal-0240z-20261218/scripts/verify_image_lb.py
  role: verifier
  note: Python 独立検証器（円直接掃引 + combinations 総当たり + (1+i) を使わない像類の直接円掃引）。サンプル 320 類全再構成 0 失敗・tight 148/148 総当たり一致・非原始ソース 600 類（定理D(iii) 完全性 + D1 の 199 LB 検査 + g 分布 + 補題G の原始性仮定が必要なことの実証）
- path: research/experiments/image-lb-universal-0240z-20261218/README.md
  role: proof
  note: 定理D (i)(ii)(iii)・補題G・halving dictionary・奇数q0 非分裂・系D1 の手証明と機械検証の全記録。0220z キット喪失からの再構築である旨を明記
- path: research/experiments/image-lb-universal-0240z-20261218/outputs/image-lb-even.json
  role: data
  note: 偶数q0 フルグリッド本番出力（212,108 類・像類 379,616・LB 76,876 検査 0 違反・tight 36・gHist {1: 227756, 2: 151860}）
- path: research/experiments/image-lb-universal-0240z-20261218/outputs/image-lb-odd.json
  role: data
  note: 奇数q0 フルグリッド本番出力（181,932 類・単一像類 181,932・LB 181,932 検査 0 違反・tight 112・smallScan アンカー 1,124）
- path: research/experiments/image-lb-universal-0240z-20261218/outputs/mutation-summary.json
  role: verification
  note: 変異 3/3 KILL（MUT-A L3p +1 → 600 失敗・MUT-B PB 反転 → 14,476・MUT-C 原始性検査反転 → 3,700）+ 決定性バイト一致（sha256 abf770e9… / 2ba6542a…）
- path: research/experiments/winner-parity-0250z-20261218/README.md
  role: proof
  note: Theorem H (i)–(iv) と Proposition T の手証明全文・winner parity 拡張の分析（12/12・q0=30例外・達成者パターン）・tight分布の導出
- path: research/experiments/winner-parity-0250z-20261218/scripts/verify_tight_achiever.py
  role: verifier
  note: Proposition T センサス一致（36=36・per-q0・per-M′）・達成者ファイバー単一（36/36）・Theorem H 逆方向（36達成者+サンプル25類・うち10類はパートナー実在でパート2直接検証）全PASS・exit 0
- path: research/experiments/winner-parity-0250z-20261218/scripts/scan_winner_parity.js
  role: experiment
  note: 全偶数q0 4..64の族別最小ncut5・first達成者数・センサス類数スキャン（17秒）
- path: research/experiments/winner-parity-0250z-20261218/outputs/tight-achiever-check.json
  role: data
  note: 検証出力（propositionT per-q0・beyond5e5 {28,30,32}・ファイバー単一・H逆方向サンプル25類）
scope: 定理D・補題G・halving dictionary・奇数q0 非分裂・系D1 は手証明の全称定理（M ≢ 0 mod 4・q0 ≥ 2・原始性は定理D で不要・系D1 は非原始ソースにも成立）。tight case の構造（148 個・4|q0 のみ・srcWinner 0/36 など）と K2575 2·witnessM 機構候補は有限観察（M ≤ 1e6・q0 ≤ 64/63）。v₂ winner パターンの機構は open。本キットは 0220z 版のサンドボックス喪失後の再構築（数学的内容は同一・数値は決定的に一致）。11×11 空盤 UNKNOWN 不変・verdicts 不消費・check.py/build.py 未実施（repo checkout なし・慣例開示）・PC 到達不可（scheduled task）。0250z 追記: Theorem H・Proposition T は手証明の全称定理。winner parity 拡張・達成者パターン・q0=30 例外は有限観察（M ≤ 1e6・q0 ≤ 64）
---

# 本文

## 定理D の証明骨子

詳細は実験キット README（artifacts 参照）。鎖:

1. **全単射** reps(2M) = (1+i)·reps(M): M 奇 ⟹ (1+i)z 両座標奇
   （|z′|² = 2M ≡ 2 mod 4）。v₂(M)=1 ⟹ z 両奇 ⟹ z′ 両偶。逆写像は
   座標偶奇の揃った rep で well-defined。
2. **PB**: (1+i)z = q0·(Px−Py, Px+Py) − (1+i)w0 と q0·t ≡ q0·(t mod 2)
   mod 2q0 から、像剰余は ρ′₀（C0 パート）と ρ′₁ = ρ′₀+(q0,q0)（C1）の
   ちょうど2つ。逆像: (1+i)w ≡ ρ′ mod 2q0 ⟹ (1+i)(w+w0) ≡ 0 mod 2q0
   ⟹ w ≡ ρ mod q0。
3. **完全性**: g = gcd(ρ′, 2q0) とすると、u/g + w″ の点は u + g·w″ = u + w′
   （g | w′・両方 [0, 2q0)）で像点と厳密に一致。完全性の実質は
   PB 逆像 + 全単射（剰余 ρ′ の 2M rep はすべて元類由来）+ g で割った
   完全類の rep がすべて PB 逆像で戻ること。g² | 2M は像 rep の存在から自動。
4. **系D1**: 像類 = 簡約分母 2q0/g の完全原始類
   （K2606 補題）⟹ ncut5 ≥ ncut*(2q0/g) = first(2q0/g)（K2554）。
   像類の原始性は g の定義から自動なので、D1 は非原始ソースにも成立。

## 機械検証の骨子（すべて PASS）

- 偶数q0 4..64: 212,108 類（K2606 センサスと完全一致）。PB 1,617,888・
  完全性 379,616/379,616・halving 151,860・E2 379,616（matchNone 0）・
  L3p 76,876・LB 76,876 検査 0 違反・tight 36・gHist {1: 227,756, 2: 151,860}。
- 奇数q0 3..63: 181,932 類。単一像類 181,932/181,932（非分裂）・
  完全性 181,932/181,932・L3p 181,932・LB 181,932 検査 0 違反・tight 112・
  smallScan アンカー 1,124 = 0530z と完全一致。
- 全単射 158,551 M・0 失敗。合計 LB 258,808 検査 0 違反
  （v₂=1 新予言 51,916 + 56,044 を含む）。
- Python 独立検証: 320 サンプル・148/148 tight 総当たり・非原始 600 類
  （g ∈ {3,5,6,7,9,10,11,13,14,15,18,22,26,30}・奇数M非原始で g ≥ 2 の実例）。
- 決定性バイト一致・変異 3/3 KILL（600 / 14,476 / 3,700 失敗）。
- first 表: 1..80（K2554）+ 81..100（K2557）+ 偶数 102..126 は
  first-even-102-198 キット（K2575 系）と first-4q シリーズの出力表と
  突き合わせ 0 不一致（検証器が起動時自動照合）。

## 残る課題

- 偶数側倍加二分法 first(2k) > first(k) の証明: 像経路は両側で使えないことが
  確定（上界側は K2606 の 58 反例・下界側は系D1 で定義的に不可能）。
  残る攻撃は ncut*(2k) の直接両側確定。
- v₂ winner パターン（k ≡ 2 mod 4 ⟹ v₂=1 winner 7/7）の機構:
  halving dictionary により「q0 上の奇数類の主張 ⟺ 同一 q0 上の v₂=1 類の
  主張」に翻訳できる。tight 一般化（ソース自身が first を達成する条件）が
  次の着地点。センサス内では偶数q0 の tight は 4|q0 のみ・ソース非winner。
- K2575 の 2·witnessM 構造の機構の全称化（16/25 の残り 9 本の説明）。

## 追記（0250z・winner-parity キット）

- **Theorem H（halving fiber・手証明）**: halving dictionary を類レベルに
  精密化。前像写像 C ↦ S(C) = (2M, q0, (1−i)ρ″) はファイバー
  {C, C′ = C+(q0/2,q0/2)}（≤2類）で分解（核はちょうど
  {(0,0),(q0/2,q0/2)}）、|S(C)| = |C| + |C′|（repr全単射）、
  S(C) の像2パートはファイバー内の repr 持有類ちょうど（点集合一致）。
  機械検証: 36達成者類 + サンプル25類（10類はパートナー実在）全PASS。
- **Proposition T**: tight ⟺ odd first達成者ファイバー。センサスで
  36=36 完全一致（達成者ファイバーは全て単一・per-q0・per-M′）。
  「tight は 4|q0 のみ」分布は達成者パターンの帰結として導出。
- **winner parity 拡張**: 両族データあり12q0で12/12成立。
  **q0=30 が新例外**（2 mod 4 で odd 達成者 811801・v₂族全体が
  M ≤ 1e6 に不在）。q0=46 の v₂ winner 791282 = 2·629² は
  K2606 ケース3反例Mと同一値。
- 詳細・証明全文は winner-parity-0250z-20261218 キット README。

