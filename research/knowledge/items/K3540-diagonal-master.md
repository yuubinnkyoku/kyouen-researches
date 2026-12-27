---
id: K3540
title: "MASTER DIAGONAL THEOREM: 全族X (単一トークン含む・空は自明)・全行ρ>=0 (和超え行も含む)・全位置π<=min(ρ,s) で H(π;X;ρ)=2(π%2) が位置に関する単純帰納で完全証明される・法則の境界は行ではなく位置 (π<=s)・row ρ=s+1 の破綻は対角位置π=s+1 に限定 (92/92族)・W定理: |X|>=2 の全族で H(ρ+1;X;ρ)=1 が ρ<=s-1 まで証明 (K3539 W1を2行延伸)・K3538 GAP-2の651低域点は定理供給になり m=2 EDGE-BLOCK の残独立仮定は {ZSTAR-2M(s-1), K3537} + 2記録点のみ"
kind: theorem
status: proved
topics: [grundy, residual-games]
aliases:
  - "MASTER DIAGONAL THEOREM + W THEOREM (2026-12-27 1108z fast lane, PROVED by hand induction with machine-checked steps): kappa=1 residual game H(R;X;z), engine K3513-pinned (blob 563e361f). MASTER: for EVERY family X (any size, single-token included, empty trivial), sum s, EVERY row rho>=0 INCLUDING rows beyond the sum, and every position pi <= min(rho, s): H(pi;X;rho) = 2*(pi%2). The boundary is POSITIONAL not row-wise: at row rho=s+1 the raw engine violates 2(pi%2) exactly at the diagonal position pi=s+1 and nowhere below (92/92 violating families, s<=9) — kit4's 'break at z=s+1' measured positions up to the row's diagonal (s+1>s), so the break is real but purely positional, and K3539's empirical residue rows z=s-1, z=s are subsumed (rows unconstrained). PROOF (induction on position pi, family and row universally quantified in the IH): base pi=0 no moves H=0. Step pi>=1: A-children (token x>=2 -> x-1, row rho) sit at (pi-1; X_A; rho) with sum s-1 and pi-1 <= min(rho, s-1): IH applies, ALL A-children share value 2((pi-1)%2); B-children (token 1 removed, row rho+1) at (pi-1; X_B; rho+1), sum s-1, pi-1 <= min(rho+1, s-1): IH applies, value 2((pi-1)%2) (X=(1) gives empty child at position 0 = 2(0%2), consistent, never queried at pi-1>=1 since s=1<pi out of domain); C-child (rho>=1) at (pi-1; X; rho-1), pi-1 <= min(rho-1, s): IH applies, value 1 XOR 2((pi-1)%2). pi odd: options {0 (A or B exists since X nonempty: s>=pi>=1), 1 (C exists since rho>=pi>=1)} -> mex 2; pi even >=2: options {2, 3} -> mex 0. Well-founded: position strictly decreases, no secondary ordering needed, no constraint on rho beyond pi<=rho ever used. QED. W THEOREM: for every multi family |X|>=2, sum s, every row 0<=rho<=s-1: H(rho+1;X;rho)=1. Proof (induction on rho): A-child (rho;X_A;rho) needs MASTER rho<=s-1 -> 2(rho%2); B-child (rho;X_B;rho+1) needs rho<=s-1 -> 2(rho%2) (single child (a=s-1) allowed); C-child (rho>=1) is the W-position of row rho-1 -> 1 XOR 1 = 0; rho even options {0} -> mex 1, rho odd {2,0} -> mex 1, base rho=0 {0} -> mex 1. QED. Extends K3539's W1 (machine-verified only to rho<=s-3) by two rows to the sharp boundary. Domain sharpness (empirical observation, NOT proved): at rho=s, W=1 fails for some families for EVEN s (144 failing (X,s) instances s<=12, e.g. (1,1)@2, (3,1),(2,2)@4) and holds for ALL families for ODD s at rho=s..s+2 (s<=11) — parity structure of the diagonal values of row-(sum+1), open. MACHINE: P1 MASTER direct s=2..12 len<=8 rows 0..s+3: 24,995 pts bad 0 (beyond-sum rows included, new content); P2 W 2,411 pts bad 0; P3 MASTER step REWRITE (options computed from the IH ALONE, any IH lookup outside the proved domain counts as a HOLE): 21,483 steps, 0 holes, 0 mismatches; P4 W step rewrite 2,411 steps 0/0; P5 sharpness 92/92 violations exactly at the diagonal; P6 TAMPER: odd-to-0 1478/1612, even-to-1 1612/1612, row-capped (denies beyond-sum rows) flags 402/402 beyond-sum pairs — the beyond-sum content is fully load-bearing. Deterministic byte-identical (audit sha256 e158347c..., reproduced identically across a full sandbox reset). xcheck5.py independent Python engine: MASTER 9,967 pts bad 0, W 1,022 bad 0, step rewrite 4,955 steps 0 holes 0 mism, W-step 632 0/0, sharpness 0. CONSEQUENCES: (1) K3539 superseded (its conjecture is now a proved theorem with a larger domain); (2) K3538's GAP-2 low region (651 points: even rr<=z0-2 -> 0, rr=z0-2+1 -> 1) is now supplied by a PROVED theorem — m=2 EDGE-BLOCK remains conditional only on {ZSTAR-2M(s-1), K3537 UPSILON-ROW} plus 2 recorded far points; (3) the K3538 log's failed naive low-region law has its exact repair: odd rr<=z carry 2, the rung z+1 carries 1. ADDENDUM (2026-12-27 1215z): the open W-parity task at rho=s is fully answered by K3545 BEYOND-SUM QUADRANT THEOREM (same single-position induction skeleton): H(s+1;X;s)=1 for odd s (W holds for every family) and exactly 2 for even s (W fails for EVERY family — the 144 recorded instances are an undercount of a universal failure), and every row rho>=s+1 collapses to 2(pi%2) for pi<=s and 1 (odd s) / 0 (even s) for pi>=s+1 (ROWS-ABOVE-SUM COLLAPSE), so the odd-s observation "W holds at rho=s..s+2" extends to ALL rows; the remaining undetermined beyond-sum region is {pi>=s+1, rho<=s-1}."
relations:
- type: extends
  target: K3539
  note: K3539の予想 (DIAGONAL+W1, s<=12有限完全) を全称証明に昇格。ドメインを「行z<=s」から「全行・位置π<=min(ρ,s)」へ拡大し、経験的残部 (z=s-1,z=s) を解消。W1の検証域ρ<=s-3を証明域ρ<=s-1へ延伸
- type: extends
  target: K3538
  note: GAP-2の651低域点 (偶数rr<=z0-2→0・rr=z0-2+1→1) が本定理で無条件供給され、条件付き定理の(iii)入力は低域について証明済みに。残独立仮定は {ZSTAR-2M(s-1), K3537} + 2記録点
- type: related
  target: K3529
  note: W定理は窓ラダー (W2はz+2開始) の直下の桁z+1を全称証明。ラダー自身との接続 (z=s+1対角位置の値構造) はopen
- type: related
  target: K3511
  note: 行z=sの対角域 (位置<=s) は全行で保護された。far-2個数規則との関係整理は次課題のまま
- type: depends_on
  target: K3513
  note: 生engine (K3513ピン・blob 563e361f)。A/B/C移動の再帰構造そのものが証明の対象
- type: related
  target: K3545
  note: 後続定理が同じ位置帰納骨格で上方領域 (π>=σ+1, ρ>=σ) を全称決定し、次課題「ρ=sでのWの偶奇構造」に完全解答 (奇数s=1・偶数s=全族でちょうど2)
artifacts:
- path: research/experiments/diagonal-proof-1108z-20261227/verify.js
  role: verifier
  note: 主検証器 (P1 MASTER直接/P2 W/P3 MASTER step-rewrite 21,483步 hole 0/P4 W step-rewrite/P5鋭性/P6 TAMPER 3種・fail-closed・決定的)
- path: research/experiments/diagonal-proof-1108z-20261227/xcheck5.py
  role: verifier
  note: 独立Python実装 (X1 MASTER直接/X2 W/X3-X4 step-rewrite/X5鋭性・全PASS)
- path: research/experiments/diagonal-proof-1108z-20261227/report.md
  role: proof
  note: 正本記録 (手証明全文・機械検証・帰納の整礎性・系)
- path: research/experiments/diagonal-proof-1108z-20261227/output5/audit.json
  role: data
  note: 主検証器実測値正本 (byte-identical・sha256 e158347c...・環境リセットを跨いで再現)
- path: research/experiments/diagonal-proof-1108z-20261227/output5/xcheck.txt
  role: data
  note: 独立検証結果正本
- path: research/experiments/diagonal-proof-1108z-20261227/MANIFEST-sha256
  role: data
  note: 全成果物のsha256正本
---
# MASTER DIAGONAL THEOREM + W THEOREM (証明)

## 定理 (全称証明)

**MASTER**: 全ての族X (単一トークン含む。空族は自明)、和s、全ての行ρ>=0
(和を超える行も含む)、全ての位置π<=min(ρ,s) について

    H(π; X; ρ) = 2(π%2)

法則の境界は**行ではなく位置** (π<=s)。row ρ=s+1 での破綻は対角位置π=s+1
に限定される (92/92族、s<=9)。kit4の「z=s+1で破綻」は対角位置 (s+1>s) まで
測っていたもので、破綻は実在するが純粋に位置的。

### 証明 (位置πに関する帰納法。IHは族・行を全称量化)

基底 π=0: 手がないので H=0。
ステップ π>=1、IH: π-1で全族・全行について主張成立。
- A子 (トークンx>=2→x-1、行ρ): (π-1; X_A; ρ)、和s-1、π-1<=min(ρ,s-1) なので
  IH適用 → 値 2((π-1)%2)。**全A子がこの単一値を共有**。
- B子 (トークン1除去、行ρ+1): (π-1; X_B; ρ+1)、和s-1、π-1<=min(ρ+1,s-1)
  なのでIH適用 → 値 2((π-1)%2)。(X=(1) の空子は位置0で値0=2(0%2)、整合。
  π-1>=1で問われることはない: s=1<πはドメイン外)
- C子 (ρ>=1→ρ-1、xor 1): (π-1; X; ρ-1)、π-1<=min(ρ-1,s) なのでIH適用 →
  値 1 XOR 2((π-1)%2)。

π奇: 選択肢 {0 (A or B、X非空ゆ存在), 1 (C、ρ>=π>=1ゆ存在)} → mex=2。
π偶 (>=2): 選択肢 {2, 3} → mex=0。
整礎: 位置は厳密に減少、二次順序は不要、π<=ρ以外の行制約は一切不要。□

**W定理**: |X|>=2 全族、和s、全行 0<=ρ<=s-1 について H(ρ+1;X;ρ)=1。
証明 (ρに関する帰納): A子 (ρ;X_A;ρ) はMASTER要件 ρ<=s-1 → 2(ρ%2)、
B子 (ρ;X_B;ρ+1) も同値、C子 (ρ>=1) は行ρ-1のW位置 (IH) → 1 XOR 1 = 0。
ρ偶 {0}→mex 1、ρ奇 {2,0}→mex 1、基底ρ=0 {0}→mex 1。□
K3539のW1 (検証域ρ<=s-3) を2行延伸して鋭い境界ρ<=s-1へ。

## ドメイン鋭性 (経験的観察、未証明)

ρ=sでのW: 偶数sでは失敗族あり (144 (X,s)点、s<=12。(1,1)@2, (3,1),(2,2)@4,
(5,1),(4,2)@6…)、奇数sではρ=s..s+2でも全族成立 (s<=11)。row-(sum+1) の
対角位置の値の偶奇構造と推察、open。

## 機械検証 (P1-P6全PASS・決定的)

P1 MASTER直接 24,995点 bad 0 (和超え行を含む)・P2 W 2,411点 bad 0・
P3 MASTER step-rewrite 21,483ステップ hole 0 mismatch 0 (選択肢値をIHのみ
から計算、IH定義域外参照はhole)・P4 W step-rewrite 2,411 0/0・
P5 鋭性 92/92 対角位置限定・P6 TAMPER 3種 (1478/1612・1612/1612・
和超え行402/402完全検出)。xcheck5.py 独立Pythonで全再現。
決定性: audit byte-identical (sha256 e158347c...、サンドボックス環境
リセットを跨いで同一再現)。

## 系

1. K3539 (予想) は本定理で昇格・置換 (ドメイン拡大・経験的残部解消)。
2. K3538 GAP-2 の651低域点は本定理で無条件供給。m=2 EDGE-BLOCK の
   残独立仮定は {ZSTAR-2M(s-1), K3537} + 2記録点のみ。
3. K3538 log の失敗した素朴低域法則の正確な修復: 奇数rr<=zは2、桁z+1は1。

## 次課題

- ρ=s でのWの偶奇構造 (row-(sum+1) 対角位置の値の法則化)。
- ZSTAR-2M(s-1) (1-free band端崩壊) がm=2 EDGE-BLOCKの最後の独立open仮定。
  A子 (1-free, min 2, 和s-1) のband端行の値 = body (s-3,2) の行値。
- K3511 far-2個数規則との接続 (行z=sの対角域は全行で保護済み)。


## ADDENDUM (2026-12-27 1215z)

K3545 BEYOND-SUM QUADRANT THEOREM が本項目の位置帰納骨格をそのまま上方
領域へ拡張し、次課題「ρ=s でのWの偶奇構造」に完全解答した:

- H(s+1;X;s) = 1 (奇数s・全族) / 2 (偶数s・全族)。偶数sは「失敗族あり」
  ではなく全族がちょうど2で失敗 (144記録は有限走査による過少計数)。
- 行 ρ>=s+1 も全称決定: π<=s → 2(π%2)、π>=s+1 → 1(奇s)/0(偶s)
  (ROWS-ABOVE-SUM COLLAPSE)。「奇数sではρ=s..s+2でも全族成立」は
  ρ>=s の全行へ拡大済み。
- 未決定領域は {π>=s+1, ρ<=s-1} に精密化。ROW-T4 高域・帯/窓プログラム
  (K3511-K3533) の残義務はすべてこの below-row 領域に局在。
