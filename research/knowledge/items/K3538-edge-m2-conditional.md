---
id: K3538
title: "EDGE-BLOCK(m=2)条件付き定理: min=2全1-free族のband端行z0-1=s-5がK3532形に従うことは{(i)子族band端崩壊=ZSTAR-2M(s-1), (ii)K3537 UPSILON-ROW, (iii)行z0-2}から従う (分解完備性bad 0・条件付きbad 0、126族s=6..16)・GAP-2は全行法則から低域653点(21.5%)の値要求に縮小 (578点w=0@偶数rr∈[0,z0-2]+1, 74点w=1@rr=z0-2+1+1, 遠方78.5%はFREE)・行z0-2構造: 偶数差分=[p(s+1),2s-6]背景反転+奇数差分は全てX=2 (遠方2ブロック対称差)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "EDGE-BLOCK(m=2) CONDITIONAL THEOREM (2026-12-27 1053z fast lane, machine-verified conditional implication, 126 1-free families min=2 (two/z0/mixed, alleq excluded) s=6..16, bad 0, + independent Python cross-implementation): kappa=1 residual game H(R;X;z). LOCALIZATION DECOMPOSITION (from K3532, now machine-proved COMPLETE and EXACT by control battery: the option set at (R;X;z0-1) for X 1-free min 2 consists exactly of (i) min-m A-children (one token t>2 reduced by 1), (ii) the 2->1 child Z (has-1, ones=1, sum t=s-1) — always a SINGLE family since reducing any 2 gives the same multiset, (iii) the C-child 1 XOR H(R-1;X;z0-2). CONDITIONAL THEOREM: assuming (i) each min-m child's value EQUALS the shared 2-token body (s-3,2) at the child band edge row s-5 (this is ZSTAR-2M(s-1), the 1-free band-edge collapse, K3529 OPEN) and (ii) K3537 UPSILON-ROW for Z at row t-4=s-5 (the K3537 exception (2,2,2,1)@t=7 never arises: its parent would be the alleq (2,2,2,2), excluded), with (iii) taken from the engine, the mex of the option set equals the K3532 EDGE-BLOCK value v(R) = body (s-2,2) row at z0-1 outside the mixed odd tail (E_X, 2s-5], E_X=q(s-m+m2), and s%2 on the tail (z0/two classes: no tail, d=0) — at EVERY R in [1, Rm], for all 126 families. CONSTRAINT PROFILE (the GAP-2 reduction): scanning which values of w = H(R-1;X;z0-2) the mex actually needs: REQUIRED (uniquely determined) at only 653 of 3042 (X,R) points (21.5%), FREE at 2389 (78.5%). Required values form exactly 3 patterns: w=0 where known options = {0} and v=2 (578 pts: the C-child must supply 1), w=1 where known={2} and v=1 (74 pts: must supply 0), w=1 where known={1} and v=2 (1 pt). POSITIONALLY (s=6..16): w=0 points lie at EVEN rr=R-1 in the whole LOW region [0, z0-2] (577 pts) plus 1 isolated far point (rr=z0-2+7); w=1 points at ODD rr=z0-2+1 (74) plus 1 isolated far point (rr=z0-2+8). The FAR region is entirely FREE — GAP-2 is reduced from a full-row law to a LOW-REGION value requirement (even positions at/below the row's own index, plus z+1), sitting on the window-ladder's home ground (K3529 W2/W3/W4 proved; a downward extension of the ladder would cover it). ROW z0-2 STRUCTURE (byproduct, B5): for m=2 non-alleq families the row z0-2=s-6 differs from the body (s-2,2) row exactly on (a) the EVEN block [p(s+1), 2s-6] where X=s%2 vs body (s+1)%2 (flipped backgrounds), and (b) odd points where X=2 (the symmetric difference of X's and body's far-2 blocks; X's far-2 block is a contiguous odd interval in all observed cases except one anomaly (3,3,2,2)@s10 with a gap; endpoint formulas UNDECODED — open). Alleq (2^k) families violate (34 diffs s<=16, data-only). Machine: B1 control (raw engine children) bad 0 — decomposition completeness; B2 conditional bad 0; B3 profile 653/2389 with exactly 3 patterns; B4 positional containment; B5 z0-2 structure evBad 0 odBad 0; B6 TAMPER 3 variants (ii-without-block-correction, E_X+2, tail-value-flip) flagged 58/58/58 of 69 at s=6..14 (all strong); B7 load-bearing: flipped required values occur at 0 of 653 points. Deterministic byte-identical audit (sha256 299ab6ed...). xcheck.py independent Python: B1/B2 bad 0 (69 fams s=6..14), pattern keys subset of the 3, positional containment, z0-2 structure bad 0. SIGNIFICANCE: the m=2 slice of K3532 is lifted from 'conjecture with machine verification' to a conditional theorem with EXPLICITLY identified dependencies: (a) ZSTAR-2M(s-1) 1-free band-edge collapse (separate lane, K3529 OPEN), (b) K3537 (conjecture, machine-verified), (c) low-region values of row z0-2 (653 points, window-ladder extension territory). Combined with K3529's proved has-1 BAND-M1 and a future ZSTAR-2M, this assembles into a full proof of EDGE-BLOCK for m=2. 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right || (iii) DISCHARGED (2026-12-27 1115z, K3539 proved as a corollary of K3519): the 653 low-region required points are now supplied by PROVED laws alone — 651 by K3519 Theorem U directly (row z0-2=s-6<=s-1 is a universal-window row: even rr<=z2 -> 0, rr=z2+1 -> 1; DIAGONAL/W1 no longer need to be assumed) and 2 isolated recorded points ((3,2,2)@s=7 rr=8 w=0, (3,3,2)@s=8 rr=10 w=1, engine-verified actuals). Dependency list shrinks: {ZSTAR-2M(s-1), K3537, DIAGONAL, W1, 2 recorded points} -> {ZSTAR-2M(s-1), K3537, 2 recorded points}. Independent recompute: research/experiments/diagonal-corollary-1115z-20261227 (C5: 653/2389, patterns {578,74,1} exact, 651 closed, both isolated asserted with actuals; xcheck.py lite s=6..12 matches) || (i) REPAIRED (2026-12-27 1115z, K3544): antecedent (i) is FALSE at exactly 2 points (parents (3,2,2)@s7 R9 and (3,2,2,2)@s9 R14 — the same two ROW-T4 exception child points), both mex-innocent (full option sets recorded, R3); B2-prime with (i)=engine truth, (ii)=K3537 form, (iii)=engine passes 126 fams s=6..16 AND 95 fams s=17,18 bad 0; dependency list {ZSTAR-2M(s-1), K3537, 2 GAP-2 points} -> {ROW-T4 single-row law + 2 A-child points, K3537, 2 GAP-2 points}; the band-wide ZSTAR-2M(s-1) is NO LONGER a dependency — only row s-5 is needed (kit: research/experiments/row-t4-collapse-1115z-20261227)"
relations:
- type: extends
  target: K3532
  note: m=2スライスの条件付き定理化。局所化補題の分解が機械的に完備 (control bad 0) し、GAP-1 (K3537)・GAP-2 (低域653点) の正確な役割が確定
- type: related
  target: K3537
  note: (ii)オプションの供給源。UPSILON-ROWの例外 (2,2,2,1)@t=7 はalleq親からのみ発生し対象外
- type: depends_on
  target: K3513
  note: (i)の仮定 = ZSTAR-2M(s-1) = 和s-1での1-free band端崩壊 (K3529 OPEN一覧「1-free band」)。E_X公式・クラス分類もK3513/K3532由来
- type: related
  target: K3529
  note: GAP-2の要求点 (低域偶数 rr<=z0-2 と z0-2+1) は窓ラダー W2/W3/W4 (proved) の延長線上。ラダーの下方向拡張が本定理の残依存を埋める
- type: depends_on
  target: K1312
  note: T-CSUM (走査範囲 R<=s+z+n-2)
- type: related
  target: K3502
  note: (i)(ii)のbody (s-3,2)・(t-1,1) の行値の根拠 (2トークン閉形式、proved)
- type: related
  target: K3519
  note: GAP-2 (iii) の低域653点のうち651点は定理Uの普遍窓 (行z0-2=s-6<=s-1) で供給され proved に (1115z・K3539経由)。残る (iii) 入力は2記録点のみ
- type: related
  target: K3544
  note: (i)の仮定は行s-5単一行のROW-T4崩壊+2A子記録点に置換可能 (B2-prime bad 0)。帯全体のZSTAR-2M(s-1)は依存から外れた
artifacts:
- path: research/experiments/edge-m2-conditional-1053z-20261227/verify.js
  role: verifier
  note: 主検証器 (B1対照/B2条件付き/B3プロファイル/B4位置/B5 z0-2構造/B6 TAMPER 3種/B7負荷・fail-closed・決定的)
- path: research/experiments/edge-m2-conditional-1053z-20261227/xcheck.py
  role: verifier
  note: 独立Python実装 (B1/B2 bad 0・パターン含有・位置含有・z0-2構造 bad 0)
- path: research/experiments/edge-m2-conditional-1053z-20261227/report.md
  role: proof
  note: 正本記録 (条件付き定理・GAP-2縮小・3パターン表・z0-2構造・次課題)
- path: research/experiments/edge-m2-conditional-1053z-20261227/output2/audit.json
  role: data
  note: 主検証器実測値正本 (2回実行 byte-identical・sha256 299ab6ed...)
- path: research/experiments/edge-m2-conditional-1053z-20261227/output2/xcheck.txt
  role: data
  note: 独立検証結果正本
- path: research/experiments/edge-m2-conditional-1053z-20261227/MANIFEST-sha256
  role: data
  note: 全成果物のsha256正本
---
# EDGE-BLOCK(m=2) 条件付き定理

## 定理 (machine-verified conditional)

min(X)=2 の全 1-free 族 X (two/z0/mixed、s=6..16、126族) について、
K3532 EDGE-BLOCK 値 v(R) は mex{(i), (ii), (iii)} に等しい:

- (i) min-m A子 → **仮定**: band端崩壊 (共通body (s-3,2) の行 s-5) [= ZSTAR-2M(s-1)]
- (ii) 2→1子 Z → **K3537** (行 t-4、(t-1,1)+偶数ブロック)
- (iii) C子 1^row_z0-2 → engine 生値

対照電池で分解の完備性を検証 (bad 0)、条件付き電池で含意を検証 (bad 0)。

## GAP-2 の縮小

C子の値が本当に必要なのは 3,042 点中 653 点 (21.5%)。3パターンのみ:
- 578点: 既知{0}, v=2 → w=0 (C子が1を供給)
- 74点: 既知{2}, v=1 → w=1 (C子が0を供給)
- 1点: 既知{1}, v=2 → w=1

位置: w=0は偶数 rr∈[0, z0-2] (低域全体) +1点、w=1は rr=z0-2+1 +1点。
遠方は全部FREE。→ GAP-2 は窓ラダー (K3529, proved) の下方向拡張で攻撃可能。

## 行 z0-2 構造 (B5)

m=2 非alleq: body との差分 = 偶数ブロック [p(s+1), 2s-6] (背景反転) +
奇数は全て X=2 (遠方2ブロックの対称差)。alleq は対象外 (34逸脱、data-only)。
遠方2ブロック端点公式は未解読 (次課題)。

## 残依存と見通し

(a) ZSTAR-2M(s-1) [独立レーン], (b) K3537 [機械検証済み予想],
(c) 低域653点の値 [窓ラダー延長]。3つが揃えば m=2 EDGE-BLOCK は全称証明になる。

## 検証

B1-B7 全 bad 0・TAMPER 3種強検出 (58/58/58)・B7 反転値出現 0 (完全 load-bearing)。
決定的 (audit byte-identical)。xcheck.py 独立実装で全再現。
## (iii) discharge (1115z追加)

K3539 が K3519 の系として proved になったことで、GAP-2 の653要求点の供給は無条件化:
651点 = 定理Uの普遍窓の値 (行 z0-2=s-6<=s-1・偶数rr<=z2→0・rr=z2+1→1)、
2隔離点 = 実測記録 ((3,2,2)@7 rr8→0・(3,3,2)@8 rr10→1・engine照合済み)。
残る仮定は (a) ZSTAR-2M(s-1) と (b) K3537 のみ (+2記録点)。


## (i) repair (1115z追加・K3544)

K3544 ROW-T4 COLLAPSE により仮定 (i) は正確に2点で偽と確定した:
親 (3,2,2)@s7 R9 (A子 (2,2,2)@rr8: 真値1 vs body 0)、親 (3,2,2,2)@s9 R14
(A子 (2,2,2,2)@rr13: 真値2 vs body 0)。ROW-T4 の2例外点と正確に同じ2点
(A子は min=2 1-free のため当然)。

両点とも mex 無害: (i) に真値を入れても body 値を入れても mex=v(R) は不変
(親 (3,2,2)@R9 はどちらも mex 2=v(9)、親 (3,2,2,2)@R14 はどちらも mex 1=v(14)、
完全オプション集合は K3544 キット R3 に記録)。これが出版済み B2 (body仮定) が
bad 0 で通過した理由。

B2-prime ((i)=engine真値・(ii)=K3537形式・(iii)=engine): s=6..16 126族 bad 0、
拡張 s=17,18 95族 bad 0。依存リストは
{ZSTAR-2M(s-1), K3537, 2 GAP-2記録点} → {ROW-T4 (行t-4単一行法則) + 2 A子記録点,
K3537, 2 GAP-2記録点}。帯全体の ZSTAR-2M(s-1) は依存から外れ、必要なのは
行 s-5 の1行のみ (mixedはK3513帯端行と一致、z0はzstar=0で帯内、alleq k>=5は帯端、
k=3,4のみ帯の外だが正確に2記録点)。最終証明では body の行 s-5 の値は
K3502 2トークン閉形式 (proved) で供給できる。
