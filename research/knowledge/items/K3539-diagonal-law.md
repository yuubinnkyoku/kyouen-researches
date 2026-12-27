---
id: K3539
title: "DIAGONAL LAW: |X|>=2 の全マルチセットX (和s) の全行 z∈[0,s] で対角線以下 H(rr;X;z)=2(rr%2) が族・zに非依存で成立 (s<=12完全・1,921(X,z)対9,079点bad 0・独立Python s<=10再現・z=s+1で破綻) + W1 RUNG: H(z+1;X;z)=1 が窓ラダー(K3529)直下の空白を埋める・K3538 GAP-2の653要求点中651点を供給し m=2 EDGE-BLOCK は {ZSTAR-2M(s-1), K3537, DIAGONAL, W1, 2記録点} に帰着"
kind: proposition
status: proved
topics: [grundy, residual-games]
aliases:
  - "DIAGONAL LAW + W1 RUNG (2026-12-27 1100z fast lane, machine-verified finite-complete, NOT yet a proof): kappa=1 residual game H(R;X;z). DIAGONAL LAW: for EVERY multiset X with |X|>=2, sum s, and EVERY row 0<=z<=s, H(rr;X;z) = 2*(rr mod 2) for all 0<=rr<=z — the below-diagonal values depend ONLY on rr parity, independent of the family X and of the row z. Verified complete s=3..12 (all multisets, len<=8): 1,921 (X,z) pairs, 9,079 points, 0 violations; domain probe s<=10: holds at z=s-2, s-1, s (0 bad), breaks at z=s+1 and z=s+2 (124 families each) — the natural domain is z<=s. W1 RUNG: H(z+1;X;z)=1 for every family |X|>=2 and z<=s-3 (same 1,921 pairs, 0 bad), both has-1 and 1-free; this fills the rung directly below the window ladder (K3529's ladder starts at z+2, so z+1 was blank). This resolves the naive low-region law failure recorded in the K3538 log: the correct form has ODD rr<=z equal to 2 (the naive form expected 0/1 only and saw 'odd rr lined with 2'). SINGLE-TOKEN LEMMA (boundary, verified a<=8, z'<=7): the family (a) at row z' follows diagonal values for rr<=a and first deviates at rr=a+1; multi families have s>=a+1 for every token a, so induction callers reach single-token children only at rr-1<=z-1<=a-2<a, strictly below the child's deviant position. HAND PROOF ROUTE (documented, boundary cases not machine-verified): double induction on (z,rr) closes z<=s-2 — A-children (token>=2 reduced) stay at row z (in-domain), 1-removal children go to z+1 (in-domain for z<=s-2), C-child to z-1, single-token children below their deviation; rr odd: multi A-children give 0, C gives 1, singles give {0,1}-valued below a+1 -> mex=2; rr even: A-children give 2 at rr-1 odd, C gives 3... full split in the item body; z=s-1 and z=s remain EMPIRICAL (verified s<=10, no proof). PAYOFF — GAP-2 CLOSURE: recomputing the K3538 constraint profile (653 unique points) shows 651 are supplied by DIAGONAL (even rr<=z0-2 -> required 0) or W1 (rr=z0-2+1 -> required 1); the remaining 2 isolated far points have verified actual values ((3,2,2)@s=7 rr=8 req 0 act 0; (3,3,2)@s=8 rr=10 req 1 act 1). Hence conditional on {DIAGONAL, W1} the (iii) input of K3538 is fully supplied and m=2 EDGE-BLOCK reduces to {ZSTAR-2M(s-1), K3537 UPSILON-ROW, DIAGONAL, W1, 2 recorded points}. Machine: S1 complete battery (1921/0/0 asserts), S2 domain probe (break at s+1 asserted), S3 single-token (bad 0), S4 closure (653 uniques recomputed, 651 closed, exactly 2 isolated with asserted identities and actual values), S5 TAMPER 3 variants (odd-to-0 648/772, w1-to-0 772/772, even-to-1 772/772 flagged — W1 fully load-bearing). Deterministic byte-identical double run (audit sha256 e822b3b8...). xcheck4.py independent Python engine: complete s=3..10 (772 pairs, 2,989 pts, bad 0), single-token bad 0, lite profile s=6..12 (126 uniques, 124 closed, same 2 isolated), both isolated values. EVIDENCE LEVEL: finite-complete machine verification, hand route covers z<=s-2 modulo boundary checking, z=s-1/s empirical. || PROVED AS COROLLARY OF K3519 (2026-12-27 1115z fast lane): DIAGONAL for z<=s-1 is K3519 Theorem U (P1) verbatim (H(t;X;z)=2(t mod 2) for t<=z, ALL multisets |X|>=2, all z<=s-1); DIAGONAL for z=s is K3519 corollary PM-NEAR-UNIVERSAL (row s = PM(s,.) on [0,M], M=q(s+1)>=s by the definition of q, and PM(s,t)=2(t%2) for t<=s); W1 is Theorem U (P2) H(z+1;X;z)=1 on the FULL domain z<=s-1 (stronger than the originally claimed z<=s-3). The 1100z hand route is superseded; z=s-1 and z=s are no longer empirical. NEW BOUNDARY (C4, complete s=3..14 all 492 families bad 0): H(s+1;X;s)=2 (s even) / 1 (s odd) — W1 fails at z=s iff s even (s even: s+1 odd <= M=s+1, in-window value 2; s odd: s+1 > M=s, PM tail value s%2=1, so W1 holds at z=s via the tail). GAP-2 DISCHARGE NOW UNCONDITIONAL: independent recomputation of the K3538 profile (653 uniques / 2389 free, patterns {578,74,1} exact) shows 651 points are supplied by Theorem U alone (row z0-2=s-6<=s-1 is a universal-window row: even rr<=z2 -> 0, rr=z2+1 -> 1) and exactly 2 isolated recorded points remain ((3,2,2)@s=7 rr=8 req 0 act 0; (3,3,2)@s=8 rr=10 req 1 act 1, engine-verified). Hence m=2 EDGE-BLOCK (K3538) dependency list shrinks to {ZSTAR-2M(s-1), K3537 UPSILON-ROW, 2 recorded points} — DIAGONAL and W1 leave the conjectural dependency list. Kit diagonal-corollary-1115z-20261227: C1 U-pattern complete s=3..14 43,530 pts bad 0, C2 PM-row complete 6,520 pts bad 0, C3 identity, C4 boundary 492 bad 0, C5 profile recompute 653/2389 + 651 closed + 2 isolated asserted with actuals, C6 TAMPER 5 variants all strongly flagged (1230/639/203/0 undetectable/257), C7 load-bearing 0; deterministic byte-identical (audit sha256 bad36badb...); xcheck.py independent Python 7,488 pts bad 0 + lite profile s=6..12 (35 fams, 126 uniques, 463 free, 124 closed, same 2 isolated with matching actuals)"
relations:
- type: extends
  target: K3538
  note: (iii)入力の供給。GAP-2の653要求点中651点がDIAGONAL (偶数rr<=z2→0) とW1 (rr=z2+1→1) で閉じ、残2隔離点 ((3,2,2)@7 rr8→0・(3,3,2)@8 rr10→1) は実測記録済み。m=2 EDGE-BLOCKは {ZSTAR-2M(s-1), K3537, DIAGONAL, W1, 2記録点} に帰着
- type: related
  target: K3529
  note: W1 RUNGは窓ラダー (W2はz+2開始) の直下の桁。DIAGONAL+W1でラダーの下方向拡張が不要になる領域を特定。GAP-2要求点の位置 (低域偶数rr<=z2 と z2+1) はこの法則の適用域そのもの
- type: related
  target: K3511
  note: pre-merge行のfar-2個数規則との関係: 行z=sでの対角域2sはfar-2ブロックの一部と解釈できる可能性 (未整理・次課題)
- type: depends_on
  target: K3513
  note: 生engine (K3513ピン・sha256 865b2f71...)。単一トークン子の値域補題はK3513の再帰構造から
- type: depends_on
  target: K3519
  note: 証明本体 (1115z)。z<=s-1は定理U (P1/P2) そのもの・z=sは系PM-NEAR-UNIVERSAL (M=q(s+1)>=s・PM(s,t)=2(t%2) for t<=s)。組み立てをdiagonal-corollary-1115zキットで機械確認
artifacts:
- path: research/experiments/diagonal-law-1100z-20261227/verify.js
  role: verifier
  note: 主検証器 (S1完全1921対/S2ドメインprobe/S3単一トークン/S4 GAP-2 closure 653再計算/S5 TAMPER 3種・fail-closed・決定的)
- path: research/experiments/diagonal-law-1100z-20261227/xcheck4.py
  role: verifier
  note: 独立Python実装 (完全s<=10・単一トークン・lite profile s=6..12・隔離2点)
- path: research/experiments/diagonal-law-1100z-20261227/report.md
  role: proof
  note: 正本記録 (DIAGONAL/W1/単一トークン補題/証明ルート/GAP-2 closure/エビデンスレベル)
- path: research/experiments/diagonal-law-1100z-20261227/output4/audit.json
  role: data
  note: 主検証器実測値正本 (2回実行 byte-identical・sha256 e822b3b8...)
- path: research/experiments/diagonal-law-1100z-20261227/output4/xcheck.txt
  role: data
  note: 独立検証結果正本
- path: research/experiments/diagonal-law-1100z-20261227/MANIFEST-sha256
  role: data
  note: 全成果物のsha256正本
- path: research/experiments/diagonal-corollary-1115z-20261227/verify.js
  role: verifier
  note: 1115z主検証器 (C0-C7・TAMPER 5種・fail-closed・決定的)。U-pattern 43,530点・PM行 6,520点・GAP-2プロファイル独立再計算653/2389・651閉鎖+隔離2点実測照合
- path: research/experiments/diagonal-corollary-1115z-20261227/xcheck.py
  role: verifier
  note: 独立Python実装 (別コード経路)。7,488点 bad 0・liteプロファイル s=6..12 (隔離2点一致)
- path: research/experiments/diagonal-corollary-1115z-20261227/report.md
  role: proof
  note: 正本記録 (K3519系としての導出・C4境界・GAP-2無条件化・電池・エビデンスレベル)
- path: research/experiments/diagonal-corollary-1115z-20261227/output/audit.json
  role: data
  note: 1115z主検証器実測値正本 (2回実行 byte-identical・sha256 bad36badb...)
- path: research/experiments/diagonal-corollary-1115z-20261227/MANIFEST-sha256
  role: data
  note: 1115zキット全成果物のsha256正本
---
> **PROOF RECORD (2026-12-27 1115Z, fast lane)**: 本項目の予想は同日 **K3540
> (MASTER DIAGONAL THEOREM, kind: theorem, status: proved)** として全称証明された。
> 証明は位置πに関する単純帰納 (族・行を全称量化、行制約不要) で、法則の真の形は
> **全行ρ>=0 (和超え行も含む)・位置π<=min(ρ,s)** に拡大される。本項目の
> 「経験的残部 z=s-1, z=s」「z<=sが自然なドメイン」の記述は位置ベースに修正
> 済み (K3540が正本)。W1も検証域ρ<=s-3から証明域ρ<=s-1へ延伸された。
> 「z=s+1で破綻」は対角位置π=s+1のみに限定されることが確定 (92/92族)。
> step-rewrite検証 (21,483ステップ, hole 0) 付き。正本・証明・検証キットは
> K3540-diagonal-master.md と research/experiments/diagonal-proof-1108z-20261227/ を参照。

# DIAGONAL LAW + W1 RUNG

## 法則 (machine-verified finite-complete、まだ証明ではない)

**DIAGONAL LAW**: |X|>=2 の全マルチセットX (和s) と全行 z∈[0,s] について

    H(rr; X; z) = 2*(rr%2)   (0 <= rr <= z)

対角線 (rr=z) 以下の値はrrの偶奇のみで決まり、族Xにも行zにも依存しない。
s=3..12 完全 (全マルチセット len<=8): 1,921 (X,z) 対・9,079点・bad 0。
ドメイン: z=sまで成立、z=s+1で破綻 (s<=10、124族)。自然なドメインは z<=s。

**W1 RUNG**: H(z+1; X; z) = 1 が全族 (has-1・1-free双方)・z<=s-3 で成立。
窓ラダー (K3529, W2はz+2開始) の直下の桁で、従来空白だった位置。

K3538 logに記録された「素朴な低域法則の失敗」(奇数rrに2が並ぶ) の正解が
これ: 奇数 rr<=z は 2、z+1 は 1。

## 単一トークン補題 (帰納の境界)

(a) は行z'で rr<=a までは対角値、最初の逸脱は rr=a+1 (a<=8, z'<=7 で検証)。
|X|>=2 の族は全トークンaで s>=a+1 なので、帰納の呼び出し先は rr-1<=z-1<=a-2<a
にしか届かず、子の逸脱位置に触れない。

## 証明ルート (手による見通し、境界は未機械検証)

(z,rr) の二重帰納で z<=s-2 まで閉じる: A子 (トークン>=2を減らす) は同一z、
1除去子は z+1 (z<=s-2でドメイン内)、C子は z-1、単一トークン子は逸脱位置未満。
- rr奇数: 多族A子は0、C子は1、単一は{0,1} → mex=2
- rr偶数: A子は2 (rr-1奇数対角値)、C子は3、単一の寄与は補題で分離 → mex=0

z=s-1, z=s は経験的 (s<=10完全検証のみ)。**証明は未完**。エビデンスレベル:
有限完全機械検証 + 未完ルート。

## GAP-2 closure (K3538への効用)

K3538プロファイルの653 unique要求点を再計算:
- 651点 = 偶数rr∈[0,z0-2] (要求0 = 対角値) + rr=z0-2+1 (要求1 = W1値)
- 2隔離点: (3,2,2)@7 rr=8 要求0 (実測0✓)、(3,3,2)@8 rr=10 要求1 (実測1✓)

よって {DIAGONAL, W1} 条件付きでK3538の(iii)入力は全供給され、
**m=2 EDGE-BLOCK は {ZSTAR-2M(s-1), K3537, DIAGONAL, W1, 2記録点} に帰着**。
残る独立仮定は ZSTAR-2M(s-1) (1-free band端崩壊, K3529 OPEN) のみ。

## 検証

S1 1921/0/0・S2 破綻位置assert・S3 bad 0・S4 653再計算651閉鎖+隔離2点assert・
S5 TAMPER 3種 648/772・772/772・772/772 (W1完全load-bearing)。
決定的 (audit byte-identical)。xcheck4.py 独立Python実装で全再現。

## 次課題

- z=s-1, z=s の経験的部分の証明への取り込み (境界ケースの機械検証)。
- K3511 far-2個数規則との関係整理 (行z=sの対角域2s)。
- alleq (2^k) の対角値: |X|>=2なのでalleqもDIAGONALに含まれる (bad 0)。
  K3538でalleqが行z0-2構造から外れていた点との対比。
## 証明 (1115z追加: K3519の系・status proved 昇格)

上の「証明ルート」は歴史記録として残すが、実際の証明はK3519の既証部品だけで完結する:

- **z<=s-1**: K3519 定理U (P1)・(P2) そのもの (全マルチセット・全行 z<=s-1)。
  W1の正しいドメインは z<=s-3 ではなく z<=s-1。
- **z=s**: K3519 系 PM-NEAR-UNIVERSAL。M=q(s+1) は s偶で s+1・s奇で s なので
  常に M>=s、[0,s] は [0,M] に含まれ、PM(s,t)=2(t%2) (t<=s)。
- **境界 (新観察・C4)**: H(s+1;X;s) = 2 (s偶・窓内値) / 1 (s奇・PM tail)。
  W1は z=s では s偶のとき不成立・s奇では tail 経由で成立。

GAP-2 discharge も無条件化: 651点は定理Uの普遍窓 (行 z0-2=s-6<=s-1) の値そのもので
供給され、残るは2隔離点 ((3,2,2)@7 rr8→0・(3,3,2)@8 rr10→1・実測照合済み) のみ。
m=2 EDGE-BLOCK の依存リストは {ZSTAR-2M(s-1), K3537, 2記録点} に縮小。

