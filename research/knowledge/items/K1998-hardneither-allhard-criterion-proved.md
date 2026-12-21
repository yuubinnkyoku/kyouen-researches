---
id: K1998
title: "命題G（all-hard判定基準）: C が奇数かつ C の全素因数が ≡ 3 (mod 4)（3を含む）ならば、その分岐の全MIXED類はhard-neither類（実現されれば必ずneither）であり、大域neither自由 ⟺ 全MIXED類未実現。系H（両側界）: scooped分岐で #実現済hard-neither類 ≤ #neither軌道 ≤ #MIXED類（下界は実現hard-neither類のneither軌道注入による）"
kind: proposition
status: proved
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, neither]
aliases: [Proposition G all-hard criterion, two-sided neither orbit bound, hard-neither full reduction]
relations:
- type: extends
  target: K1994
  note: 系E（単位ごとのhard/soft判定: ℓ≡3 mod 4なら全jでhard、j≥1ならhard）と系F（全決定単位hardのMIXED類=hard-neither類）を分岐レベルの判定基準に統合
- type: extends
  target: K1996
  note: 系E'（3単位は決定されれば常にhard: j∈[1,k−1]でブロック側付値j<k、w²≡−1 mod 3不可解）を分岐レベルの判定基則に組み込む。命題Gの条件「全素因数≡3 mod 4」は3自身を含む
- type: related
  target: K1992
  note: 系Hの下界は軌道類不変性（実現類⟷軌道の全単射）とK1992補題4（同類→同軌道・異類→異軌道）による実現hard-neither類のneither軌道への単射
- type: related
  target: K1993
  note: e4のthreshold PASS分岐のうち3つ（pos(1018,101)/pos(21865,3074)/neg(33973,17876)）が命題G条件を満たす（大域neither自由の構造的説明: 全MIXED類が未実現であることと整合）
artifacts:
- path: research/experiments/e7-hardneither-census-20261209/scripts/e7_hardneither_census.js
  role: verifier
  note: S10bで命題Gを95候補分岐で機械検証（条件を満たす21分岐すべてall-hard、違反0、条件外の偶然all-hard 0件）。S10で系H下界の実例（pos(89,17)の実現hard-neither 2類）と系F直接検査（4点すべてneither）を確認
- path: research/experiments/e7-hardneither-census-20261209/README.md
  role: derivation-record
---

# 命題G（all-hard判定基準）と系H（両側界）（K1998）

## 0. 設定

K1994/K1996の設定を引き継ぐ。分岐 (sign, p, q)、C = p ∓ q > 0、
gcd(C, pq) = 1。単位は C の素因数分解 C = 2^t·∏ℓ^k の各素数冪。
決定単位（σ ∈ {±1} が決まる単位）のhard性（K1994系E・K1996系E'）:

- 奇素数 ℓ ≠ 3、ℓ ≡ 3 (mod 4): j = v_ℓ(g) によらず常にhard
  （j = 0 なら w² ≡ −1 (mod ℓ) が不可解、j ≥ 1 なら v_ℓ(w²+1) = 0）。
- ℓ = 3: 決定単位は j ∈ [1, k−1]（K1996補題A'）で常にhard
  （v₃(w²+1) = 0 常時、ブロック側付値 j ≤ k−1 < k）。
- ℓ ≡ 1 (mod 4): j = 0 でsoft（w² ≡ −1 (mod ℓ^k) で脱出可能）。
- 2単位: 無条件hard ⟺ t ≥ 3（かつ j ≤ t−2）。t ≤ 2 は決定されても
  無条件hardではない。

MIXED類（σ = +1 と σ = −1 の決定単位を両方持つ類）がhard-neither類
（実現されれば必ずneither）であることは、全決定単位がhardであることと
同値（K1994系F）。

## 1. 命題G（all-hard判定基準）

**命題G.** C が奇数（t = 0）で、C のすべての素因数が ≡ 3 (mod 4)
（3自身を含む）とする。このとき当該分岐のすべてのMIXED類は
hard-neither類である。特に（系D'と合わせ）

  大域neither自由 ⟺ すべてのMIXED類が未実現。

**証明.** C 奇数より2単位は存在しない。単位はすべて奇素数冪 ℓ^k
（ℓ ≡ 3 (mod 4)）。ℓ ≠ 3 のとき決定単位は任意の j でhard
（K1994系E）。ℓ = 3 のとき決定単位は j ∈ [1, k−1] で常にhard
（K1996系E'）。よって任意のMIXED類の決定単位はすべてhardであり、
K1994系Fによりhard-neither類である。□

**注意（逆の方向は有限観察）.** 95候補分岐では逆も成立した:
命題Gの条件を満たさない all-hard 分岐は0件（e7 S10b、機械検証）。
ただし一般の逆命題（C が ≡ 1 (mod 4) の素因数を持つか偶数なら
soft MIXED類が存在する）は証明しておらず、主張しない。
（soft類の存在は j = 0 の ≡ 1 (mod 4) 単位または j = t−1 の2単位が
決定されたMIXED類の実在に依り、一般には保証されない。）

## 2. 系H（neither軌道数の両側界）

**系H.** scooped分岐（95候補では全分岐）において

  #{実現されたhard-neither類} ≤ #neither軌道 ≤ #MIXED類。

**証明.** 上界は系D'（K1994系D + K1996）。下界: 実現された
hard-neither類を1つ取る。実現類⟷軌道の全単射（K1994命題 + K1992補題4）
により、その類に属する軌道が存在する。軌道類不変性により軌道上の
全点がこの類に属し、系Fによりその全点はneither。よってこの軌道は
neither軌道である。相異なる類の軌道は相異なる（K1992補題4）ので、
実現hard-neither類の集合からneither軌道の集合への単射が得られる。□

（実現類の検出は有限観察（センサス窓内）であり、下界は「窓内で
実確認されたneither軌道の個数」の意味で有効。窓外の実現は下界を
上げるだけで壊さない。）

## 3. エピステミック状態

- 命題G・系Hは紙証明（proved）。95分岐への適用・逆方向の有限観察は
  e7キットによる機械検証（K1999）。
- 11×11空盤の大域neither自由性はUNKNOWNのまま。verdicts不消費。
  WIN/LOSS裁定はchain ownerのみ。
