---
id: K1976
title: "E2 flip特徴付け（Prop F）: main有効点のflip有効 ⟺ C|6w ⟺ C₀|w、C₀=∏_{ℓ^k‖C}ℓ^{max(k−v_ℓ(6),0)}。Q={C₀|w∧C₀|r}は分岐作用の整数線形性で軌道閉包（w'=uw+bL·v·r, r'=aL·v·w+ur）なので、Q軌道（quartet/family）は永久にboth有効。フリップ全有効19分岐（K1974 S7）のcensus点はすべてC₀|w∧C₀|rを満たす（機械確認、gcd(w)・gcd(r)表つき）: family 3（pos(2,1) C₀=1、pos(1405,37) C₀=228=gcd|w|、pos(53353,1405) C₀=8658=gcd|w|。neg(5,4)とpos(37,1)は混合2で19に入らない）、quartet 8（pos(65,29)、pos(16690,593)、neg(33973,17876)、neg(53,41) gcd|w|=812301=47·17283、pos(89,17)、pos(21865,3074)、neg(46804,28013)、neg(65,41)。quartet 11分岐のうちneg(548,325)/neg(221425,141121)/neg(51965329,26995669)の3分岐は110 census表に現れない（census box外））、独立8（neg(1,1)、neg(25,13)、neg(949,493)/neg(36037,18721)/neg(1368457,710905)のneg鎖、pos(2026009,53353)、pos(301729,60817)、pos(257,34)）。τ構造: family鎖のτ分子はPell(10)のr値 721・27379・1039681（分母は分子/19…の36倍列）、quartet対はτ分子=相手の分母（47, 16097, 53, 18791）。19分岐のcensus軌道がQ軌道であることの「なぜ」（非原始性47|w,r等の起源）は未解決"
kind: proposition
status: proved
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, census, orbit-invariance]
aliases: [flip characterization C0, Q orbit closure, all-flip 19 branches, tau Pell(10) numerators, permanent both-validity]
relations:
- type: extends
  target: K1974
  note: フリップダイコトミー全有効19分岐（K1974 S7）の構造を特徴付け。K1974次課題「フリップ全有効19分岐の構造特徴付け（quartet Q=72対の分岐が多い。τ分子がPell(10)のr値27379・1039681と一致）」に回答: 判定は C₀|w に帰着し、census点の C₀|w∧C₀|r が19分岐すべてで成立、Qの軌道閉包性がquartet/familyの永久both有効性を説明
- type: extends
  target: K1975
  note: Prop Fの証明はT1/T5の上に構築（main有効 C|s⁺ と flip C|s⁻ の差が6w、C|6w⟺C₀|w）。Q軌道閉包は作用の整数線形性そのもの
- type: related
  target: K1957
  note: quartet分岐（Q=72対）11個が19分岐に含まれる。quartet円の両側有効性がProp Fで説明される
- type: related
  target: K1946
  note: 19分岐のτアンカー（3/1, 19/18, −6/47, −6/19）一致。UNIFORM（全census行がflip有効）の十分条件としてQ軌道性を特定
artifacts:
- path: research/experiments/e2-split-flip-20261209/scripts/e2_split_flip.js
  role: verifier
  note: S4（668行 flip⟺C|6w⟺C₀|w）+S5（ダイコトミー19/89/2・アンカー5件・19分岐のC/C₀/τ/allC0|w/allC0|r/gcd表）
- path: research/experiments/e2-split-flip-20261209/output/run1.log
  role: log
- path: research/experiments/e2-split-flip-20261209/README.md
  role: derivation-record
---

# E2 flip特徴付けとフリップ全有効19分岐の構造（K1976）

## Prop F（証明）

main有効点（C | s⁺ = r+3w）に対し: flip有効 ⟺ C | s⁻ = r−3w = s⁺ − 6w。
C | s⁺ のもとで C | s⁻ ⟺ C | 6w。さらに C | 6w ⟺ C₀ | w、
C₀ = ∏_{ℓ^k‖C} ℓ^{max(k−v_ℓ(6),0)}（ℓ毎に ℓ^k | 6w ⟺ ℓ^{k−v_ℓ(6)} | w）。∎

## Q軌道閉包（証明）

Q = {(w,r): C₀|w ∧ C₀|r}。分岐作用 w' = u·w + bL·v·r, r' = aL·v·w + u·r は
(w,r)の整数線形結合なので、C₀|w ∧ C₀|r なら C₀|w' ∧ C₀|r'（逆作用も同様）。
よって **Qは軌道閉包**。main有効点でC₀|wならflip有効（Prop F）なので、
**Q軌道は永久にboth有効**（quartet/family軌道の観察的永続性の説明）。∎

## フリップ全有効19分岐の構造（機械確認）

ダイコトミー: 全有効19 / 全無効89 / 混合2（neg(5,4) 36/76, pos(37,1) 8/12）。
19分岐すべてで、全census点が C₀|w ∧ C₀|r（Prop F + Q閉包と整合: census軌道が
Q軌道）。flip有効census行は228行（19分岐184行 + 混合44行）。

19分岐（C, C₀, τ, タグ）:

| 分岐 | C | C₀ | τ | タグ |
|---|---|---|---|---|
| pos(2,1) | 1 | 1 | 3/1 | family |
| neg(1,1) | 2 | 1 | 0 | 有限分岐 |
| neg(25,13) | 38 | 19 | −6/19 | |
| pos(1405,37) | 1368 | 228 | 721/684 | family |
| neg(949,493) | 1442 | 721 | −228/721 | |
| pos(53353,1405) | 51948 | 8658 | 27379/25974 | family |
| neg(36037,18721) | 54758 | 27379 | −8658/27379 | |
| pos(65,29) | 36 | 6 | 47/18 | quartet |
| pos(16690,593) | 16097 | 16097 | 17283/16097 | quartet |
| neg(33973,17876) | 51849 | 17283 | −16097/51849 | quartet |
| neg(53,41) | 94 | 47 | −6/47 | quartet |
| pos(89,17) | 72 | 12 | 53/36 | quartet |
| pos(21865,3074) | 18791 | 18791 | 24939/18791 | quartet |
| neg(46804,28013) | 74817 | 24939 | −18791/74817 | quartet |
| neg(65,41) | 106 | 53 | −12/53 | quartet |
| pos(2026009,53353) | 1972656 | 328776 | 1039681/986328 | |
| neg(1368457,710905) | 2079362 | 1039681 | −328776/1039681 | |
| pos(301729,60817) | 240912 | 40152 | 181273/120456 | |
| pos(257,34) | 223 | 223 | 291/223 | |

構造的観察:

1. **family鎖**: pos(2,1) → pos(1405,37) → pos(53353,1405) → pos(2026009,53353) の
   τ分子 3, 721, 27379, 1039681（Pell(10)のr値列、K1944族9bの Lucas-38 構造）。
   対応するneg鎖 neg(949,493), neg(36037,18721), neg(1368457,710905) は
   τ分母に同じPell値を持つ（−228/721, −8658/27379, −328776/1039681）。
   C₀ = gcd|w| が正確に一致する分岐がある（pos(1405,37): C₀=228=gcd|w|、
   pos(53353,1405): C₀=8658=gcd|w|）。
2. **quartet対**: pos(65,29) τ=47/18 と neg(53,41) τ=−6/47（47共有）、
   pos(16690,593) τ=17283/16097 と neg(33973,17876) τ=−16097/51849（16097共有）、
   pos(89,17) τ=53/36 と neg(65,41) τ=−12/53（53共有）、
   pos(21865,3074) τ=24939/18791 と neg(46804,28013) τ=−18791/74817（18791共有）。
   quartet Q=72対（K1957）のpos/neg分岐がτの分子・分母で鎖になる。
3. **非原始性**: neg(53,41) の gcd|w| = 812301 = 47·17283、gcd|r| = 756559。
   census点が C₀ の倍数を成因に持つ（K1974次課題の「点の非原始性47|w,r等が一因」
   の定量確認）。

## エピステミック状態

- Prop F と Q軌道閉包は紙証明つき全称命題（proved）。
- 「19分岐のcensus点がすべてC₀|w∧C₀|r」は668行の有限機械確認（computed事実）。
  「census軌道がQ軌道 ⟺ 全有効」の必要十分性の一般証明（なぜこの19分岐の
  最小解だけがQ構造を持つか、非原始性の起源）は open。
- τ/Pell(10) 対応は観察的構造（K1944/K1946と整合、新規の一般則としては未証明）。
- check.py/build.py 未実行（repo checkoutなし・パソコン到達不可・慣例開示）。

## 次の課題

- 19分岐のQ構造の起源: 分岐の最小解が非原始的（C₀ | gcd(w,r)）になる算術的条件。
  quartet Q=72構成（K1953/K1957）との双方向インポート。
- pos(89,17) はquartetかつ全有効19分岐に入るが、同時に box内にneither軌道を持つ
  （K1977）。Q軌道（both）と非Q軌道（neither）が同一分岐で共存する構造。
