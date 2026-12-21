---
id: K2022
title: "補題K（2進パリティロック）: pq奇数・2^t‖C の分岐で j=v₂(g)=t−1 のz類は v₂(M)=3・z奇数。類合同 X₁≡z·r₁ (mod M) を mod 2 で落とすと X₁≡r₁、min(v₂(X₁),v₂(r₁))=0 と合わせて両奇数、すなわち類の全実現点で v₂(w)=v₂(r)=t−1 ちょうど、ゆえに s±=2^{t−1}(r̄±3w̄)（r̄,w̄奇）から v₂(s±)≥t: soft 2単位は両側を常に割り切り決してブロックしない（K2012§1の有限観測を定理化、t=1の「自動」も同じ機構）。系L（soft MIXED強制）: soft側=σ=+1のMIXED類の全実現点はちょうどmain（σ=−1側は全奇でcap-hard、s⁻をブロック）、σ=−1側softならちょうどflip。系M（三分律）: scooped分岐のMIXED類は hard-neither（F″）∪ main強制 ∪ flip強制 の完全排他分類で、neither点はhard-neither類にのみ実現可能 ⟹ #neither軌道 ≤ #hardF″類（大域 44,254→39,390、pos(89,17) 36→24、55分岐で精密化）、hardF″=0分岐ならscooped前提下で大域neither自由が無条件証明（95分岐中0個）。系N（cap-open PURE強制）: cap-open PURE±1類（唯一の決定単位=soft 2単位）の全実現点はちょうどboth（K2012系I(iii)の有限観測を定理化）"
kind: proposition
status: proved
topics: [circle-4, branch-structure, flip-dichotomy, quartet, pell-equation, neither]
aliases: [Lemma K 2-adic parity lock, soft 2-unit never blocks, Corollary L soft MIXED forcing, Corollary M trichotomy neither bound, Corollary N cap-open PURE exactly both]
relations:
- type: depends_on
  target: K2012
  note: 補題A/B/A'（被覆深さ・neutral被覆）・補題J（奇単位cap-hard・2単位soft性 j=t−1）・系F″・系I が前提。類合同 X/g ≡ z·(r/g) (mod M)（K1994類モデル）と j=min(v₂(w),v₂(r)) を使用
- type: extends
  target: K2012
  note: §1「j=t−1でblocked側v₂=tちょうど」・§5(iii)「cap-open 292点すべてboth」の2件の有限観測を補題K・系Nで定理に昇格。系F″-soft 4,864類の決定問題（e8ログ次候補(a)(c)）を系L/Mで閉じる
- type: extends
  target: K1998
  note: 系Hの上界 #neither軌道 ≤ #MIXED類 を #hardF″類へ精密化（大域 44,254→39,390、pos(89,17) 36→24）
- type: related
  target: K1996
  note: 系D'（neither点の類はMIXED）と合わせ、neither点の類はhard-neither MIXED類に限定
artifacts:
- path: research/experiments/e9-soft-forcing-20261209/scripts/e9_soft_forcing.js
  role: verifier
  note: S8cで補題K（類レベル24,216類+点レベル704点・違反0）と補題J 2単位hard場合（632点・違反0）、S9bで系L/M（三分律39,390/2,432/2,432・点クロス表違反0）、S9cで系N（292点ちょうどboth・違反0）、S10bで系M帰結（上界精密化・pos(89,17) 36→24）を機械検証
- path: research/experiments/e9-soft-forcing-20261209/README.md
  role: derivation-record
---

# 補題K（2進パリティロック）と系L/M/N（K2022）

## 0. 設定

K2012の設定を引き継ぐ。分岐 (sign, p, q)、C = p ∓ q > 0、
gcd(C, pq) = 1、pq奇数、2^t‖C（t ≥ 1、2単位 2^t は補題Bスコープ内）。
s⁺ = r + 3w、s⁻ = r − 3w。z類 (g, z): g² | N' = aL·cL、
M = |N'|/g²、z² ≡ D (mod M)、D = aL·bL = aL·pq。実現点 (w, r) の類は
X = aL·w、g = gcd(X, r)、X/g ≡ z·(r/g) (mod M)（K1994類モデル）。
j = v₂(g) = min(v₂(w), v₂(r))（v₂(aL) = 0）。単位の被覆:
σ=+1 ⟹ ℓ^{2k−j} | s⁻、σ=−1 ⟹ ℓ^{2k−j} | s⁺、neutral (j ≥ k) ⟹
ℓ^k | s⁺ かつ ℓ^k | s⁻（補題A/B/A'）。

## 1. 補題K（2進パリティロック）

**補題K.** pq奇数・2^t‖C（t ≥ 1）とし、z類 (g, z) が j = v₂(g) = t−1 を
満たすとする。このとき:

(i) v₂(M) = 3 かつ z は奇数。
(ii) この類の任意の実現点 (w, r) は v₂(w) = v₂(r) = t−1 ちょうど。
(iii) したがって v₂(s⁺) ≥ t かつ v₂(s⁻) ≥ t、すなわち soft 2単位 2^t は
両側を常に割り切り、決してブロックしない（脱出は常に成立）。

**証明.** (i) aL = 9pq ± 2C² は奇数（9pq奇数、v₂(2C²) = 1+2t ≥ 3）なので
v₂(aL) = 0、cL = ∓2C² より v₂(cL) = 1+2t。よって v₂(N') = 1+2t、
v₂(M) = 1+2t−2j = 1+2t−2(t−1) = 3。D = aL·pq は奇数。z が偶数なら
z² ≡ 0 (mod 4)、一方 z² ≡ D (mod M) と 4 | M（v₂(M) = 3）より
D ≡ 0 (mod 4) となり D奇数に矛盾。よって z奇数。

(ii) 実現点の類が (g, z) なら X/g ≡ z·(r/g) (mod M)。X₁ = X/g、
r₁ = r/g と置くと v₂(aL) = 0 より
min(v₂(X₁), v₂(r₁)) = min(v₂(w), v₂(r)) − j = 0。
2 | M なので合同を mod 2 で落とすと X₁ ≡ z·r₁ ≡ r₁ (mod 2)（z奇数）。
両者が同じ偶奇で min = 0 なら両方奇数。よって v₂(X₁) = v₂(r₁) = 0、
すなわち v₂(w) = v₂(r) = v₂(g) = t−1 ちょうど。

(iii) r̄ = r/2^{t−1}、w̄ = w/2^{t−1} は (ii) より両方奇数。
s± = r ± 3w = 2^{t−1}(r̄ ± 3w̄) で r̄ ± 3w̄ = 奇数 ± 奇数 = 偶数。
よって v₂(s±) ≥ t、2^t | s⁺ かつ 2^t | s⁻。□

K2012§1の2単位版は「j = t−1 のとき blocked側 v₂ = t ちょうどが実現する」
を観測（t=2,3）としていたが、blocked側が常に t に**到達する**こと
（下界）は証明しておらず、t=1 の「6w・2r の因子2から自動」も機構が
示されていなかった。補題Kは (iii) で両側 ≥ t を証明し（被覆側は類機械に
より ≥ 2t−j = t+1、blocked側は補題Kにより ≥ t、K2012の (0.4) により
≤ t、ゆえに blocked側は = t ちょうど）、t=1 も含めてすべてこの
パリティロック機構に帰着させる。

## 2. 系L（soft MIXED強制）

**系L.** scooped分岐のMIXED類で、soft側（cap-hard でない決定単位しか
ない側）が σ=+1 側である（すなわち σ=+1 決定単位が soft 2単位
j = t−1 ただ1個）ならば、類の全実現点は **ちょうど main**。
soft側が σ=−1 側ならば **ちょうど flip**。

**証明.** soft側 = σ=+1 とする（対称）。分岐の2単位は高々1個で、
奇決定単位はすべてcap-hard（K2012補題J/A'）なので、hardP=false は
「σ=+1 決定単位 = soft 2単位ただ1個」と同値。MIXEDゆえ σ=−1 決定単位が
存在し、それは2単位でない（2単位はσ=+1）ので奇単位、cap-hard。
任意の実現点で: soft 2単位は補題Kより s⁺・s⁻ の両方を割る。
σ=−1 単位は定義より s⁺ を深さ 2k−j ≥ k+1 で被覆、neutral単位は両側を
被覆。よって全単位が s⁺ を割り C | s⁺（main or both）。一方 σ=−1 奇単位は
blocked側 s⁻ を v_ℓ < k で抑える（補題J/A'）ので C ∤ s⁻。
ゆえに点はちょうど main。□

## 3. 系M（三分律とneither軌道上界）

**系M.** scooped分岐の任意のMIXED類は
hard-neither（系F″: 両側にcap-hard決定単位）／ main強制（系L）／
flip強制（系L）のいずれかちょうど1つであり、

(a) neither点はhard-neither類にのみ実現し、
    #neither軌道 ≤ #hardF″類（分岐ごと、大域では 44,254 → 39,390）。
(b) 大域neither自由 ⟺ すべてのhard-neither類が未実現。
(c) hardF″ = 0 の分岐はscooped前提下で大域neither自由（無条件）。

**証明.** capHardOf = hardP ∧ hardM（K2012系F″）で、2単位は高々1個・
単一のσを持つので、F″-soft ⟺ hardP=false か hardM=false のちょうど一方
（MIXEDは両符号の決定単位を持ち、soft側と逆側の決定単位はすべて奇で
cap-hard、ゆえに逆側は必ずhard）。三分律の排他性は系F″・系Lによる。
(a) neither点の類はMIXED（K2012系I・K1996系D'）で、soft MIXED類は
main/flip点のみ（系L）、both点はMIXED類で不可能（K2012系I(iv)）なので、
neither ⟹ hard-neither類。軌道は類を保存する（K1975系T5）ので
neither軌道の類はhard-neither類、#neither軌道 ≤ #hard-neither類。
(b)(c)は直ちに従う。□

系Lの対称性より、soft類の個数は main強制と flip強制で同数
（(g,z) ↔ (g,−z) の不動点なしペアリング: z奇数と v₂(M)=3 より
−z ≢ z (mod M)、2単位のσは μ → −μ で反転、奇単位のσも反転し
MIXEDはMIXEDに留まる。e9で 2,432+2,432 を確認）。

## 4. 系N（cap-open PURE強制）

**系N.** scooped分岐のPURE±1類で、決定単位が soft 2単位（j = t−1）
ただ1個（cap-open）ならば、類の全実現点は **ちょうど both**。

**証明.** PURE+1（cap-open）の決定単位は soft 2単位ただ1個でσ=+1、
他の単位はすべてneutral（'D'を含む類はDEADで実現点を持たない）。
soft 2単位は補題Kより s⁺・s⁻ の両方を割り、neutral単位は両側を割る。
よって全単位が両側を割り C | s⁺ かつ C | s⁻、点はboth。□

K2012系I(iii)は cap-open を flip|both（PURE+1）として有限観測
（292点すべてboth）に留めていたが、系Nにより「ちょうどboth」が定理と
なり、cap-open類がmain点・neither点を実現する可能性は排除された。
これにより K2012系I の全ケース（PURE0/PURE±1-hard/cap-open/MIXED）が
定理で閉じ、neither点はhard-neither MIXED類にのみ実現する（系M(a)）。

## 5. エピステミック状態

- 補題K・系L・系M・系N は紙証明（proved）。前提はK2012（補題A/B/A'/J・
  系F″・系I）、K1994類モデル、K1975系T5（軌道の類不変性）。
- 95分岐への適用・計数（hardF″ 39,390、main/flip強制 2,432+2,432、
  点クロス表、上界精密化55分岐、pos(89,17) 36→24、hardF″=0分岐0個）は
  e9キットによる有限計算（K2023）。
- #neither軌道 ≤ #hardF″類 は類の個数による上界であり、大域neither自由
  の証明ではない。実現判定は長期レーン。
- 11×11空盤はUNKNOWN（消費しない）。verdicts不消費。
  WIN/LOSS裁定はchain ownerのみ。
