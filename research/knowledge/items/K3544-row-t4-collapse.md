---
id: K3544
title: "ROW-T4 COLLAPSE (1-free min=2): 行t-4のbody (t-2,2)への単一行崩壊・例外正確に2点 (alleq (2^3)@R8=1・(2^4)@R13=2、いずれも必要行がalleq帯の下)・K3538 antecedent (i)の修復 (B2-prime: 真値A子+K3537+engine C子でmex=v(R)、s=6..18 bad 0)・m=2 EDGE-BLOCKの依存からZSTAR-2M(s-1)が外れ単一行法則+2記録点に縮小"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "ROW-T4 COLLAPSE (2026-12-27 1115z fast lane, complete machine verification t=6..20, 367 families, 12,511 points, exactly 2 exceptions, + independent Python cross-implementation): kappa=1 residual game H(R;X;z). For EVERY 1-free family X with min(X)=2, |X|>=3, sum t (classes alleq/z0/mixed all included), row_{t-4}(X) = row_{t-4}((t-2,2)) at EVERY R in [0, t+(t-4)+n-2] (T-CSUM, K1312) EXCEPT exactly two recorded points: (2,2,2)@t=6 row 2 R=8 (X=1, body=0) and (2,2,2,2)@t=8 row 4 R=13 (X=2, body=0). EXCEPTION STRUCTURE: both are alleq families whose needed row t-4=2k-4 lies strictly BELOW their collapse band (alleq zstar per K3513: (2^3)->4, (2^4)->5, k>=5 -> 2k-4 = exactly the band edge, dist=4); hence exceptions are confined to k=3,4, and (2^5)..(2^10) (t=10..20) are all clean; z0 (3,2,2)@t7 and (3,3,2)@t8 are clean (inside the zstar=0 band). K3538 ANTICEDENT-(i) REPAIR: K3538's assumption (i) (every A-child equals the shared body (s-3,2) at row s-5, labeled ZSTAR-2M(s-1)) is FALSE at exactly these two child points (parents (3,2,2)@s7 R9 and (3,2,2,2)@s9 R14). B2-PRIME (machine-verified): replacing (i) with TRUE engine A-child values, keeping (ii) = the K3537 UPSILON form and (iii) = engine C-child, the mex equals the K3532 EDGE-BLOCK value v(R) at EVERY R for ALL 126 families s=6..16 AND the extension s=17,18 (95 families, two 2 / z0 0 / mixed 93), bad 0. The two exception points are mex-innocent (full option sets recorded: true-i and body-i give the same mex = v; parent (3,2,2)@R9 {i:1,ii:0,iii:1} and {i:0,ii:0,iii:1} both mex 2 = v(9); parent (3,2,2,2)@R14 {i:2,ii:0,iii:3} and {i:0,ii:0,iii:3} both mex 1 = v(14)), which explains why the published B2 (body-assumed (i)) passed despite the false antecedent. DEPENDENCY UPDATE: the m=2 EDGE-BLOCK remaining dependencies {ZSTAR-2M(s-1), K3537, 2 GAP-2 points} -> {ROW-T4 (this item, single-row law) + 2 A-child recorded points, K3537, 2 GAP-2 recorded points}. The full-band conjecture ZSTAR-2M(s-1) is NO LONGER a dependency: only the single row t-4 is needed, whose mixed part is exactly the K3513 ZSTAR-2M band-edge row, z0 part is inside the zstar=0 band, alleq k>=5 part is the band edge itself, and k=3,4 are the 2 recorded points; in the eventual proof the body values at row s-5 are supplied by the K3502 2-token closed form (proved). Machine (verify.js, deterministic, fail-closed): X0 engine-vs-raw bad 0 / R1 census 367 fams {alleq 8, z0 2, mixed 357}, 12,511 pts, exceptions exact with values / R2 alleq table (2^3)..(2^10) + z0 clean + exception row context / R3 mex-innocence option dumps / R4 B2-prime 126 fams bad 0, true-i-differs-from-body at exactly 2 points / R5 extension 95 fams bad 0, 0 diff points / R6 TAMPER 5 variants all strong (ii-noblk 59/69, v-E+2 58/69, v-tailflip 58/69, i-xor 69/69, iii-xor 69/69). Deterministic byte-identical audit (sha256 f5ba005b...). xcheck.py (independent Python raw recursion, separate code path): P1 census t=6..14 (65 fams, 1,497 pts, both exceptions exact), P2 B2-prime s=6..12 (35 fams bad 0, diffs exactly the same 2 points), P3 exception values + (2^5)@t10 clean + z0 clean. Universal proof route (1108z scoping confirmed): low region R<=min(z,t) auto-agrees by K3540 MASTER (proved); the remaining obligation is the high region R in [t-3, Rm] only. 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right || EXTENSION (1115z same-session addendum, ext.js + xcheck-ext.py, deterministic + independent Python): census t=21..24 complete (613 fams, 28,433 pts, 0 exceptions -> ROW-T4 machine-verified t=6..24, 980 fams, 40,944 pts, still exactly the 2 recorded exceptions; alleq (2^11)@t22 and (2^12)@t24 clean, k>=5 rule holds through k=12); B2-prime s=19..22 (394 fams {two 4, z0 0, mixed 390} bad 0, 0 new true-vs-body diffs -> s=6..22, 615 fams bad 0); published-B2 body form also bad 0 through s=22; GAP-2 profile s=6..22 (4,776 required / 17,161 free, patterns {4424,351,1}; s=6..16 subset exactly reproduces the published 653/3042 {578,74,1}): Theorem-U-unsupplied points remain EXACTLY the 2 recorded points, the 2-point law is stable through s=22"
relations:
  - type: extends
    target: K3513
    note: ZSTAR-2M の帯端行 (mixed min=2, zstar=t-4) の単一行抽出。alleq帯の外の点 (2^3)@row2・(2^4)@row4 は新規データ。ROW-T4は帯全体の予想より真に弱い (必要な1行のみ)
  - type: related
    target: K3538
    note: antecedent (i) の修復。仮定「A子=body at row s-5」は正確に2点で偽 (親(3,2,2)@s7 R9・(3,2,2,2)@s9 R14)。B2-prime (真値(i)+K3537(ii)+engine(iii)) は s=6..18 全221族で v(R) 再現・2点はmex無害。依存リスト {ZSTAR-2M(s-1), K3537, 2 GAP-2点} → {ROW-T4+2 A子点, K3537, 2 GAP-2点}
  - type: depends_on
    target: K1312
    note: T-CSUM tail定理 (proved)。行比較の R<=t+z+n-2 完全性の根拠
  - type: related
    target: K3502
    note: 最終証明で body (t-2,2) の行 t-4 の値は2トークン閉形式 (proved) で供給可能
  - type: related
    target: K3540
    note: 低域 R<=min(z,t) はMASTER対角値 (proved) で自動一致。残義務は高域 [t-3, Rm] のみ (1108zスコーピングの実行)
  - type: related
    target: K3537
    note: B2-primeの(ii)側 (変更なし)。ROW-T4とK3537が揃えば m=2 EDGE-BLOCK の残依存は4記録点のみ
artifacts:
  - path: research/experiments/row-t4-collapse-1115z-20261227/verify.js
    role: verifier
    note: 主検証器 (X0/R1..R6・TAMPER 5種・fail-closed・決定的)。367族12,511点・例外正確に2点・B2-prime 221族 bad 0
  - path: research/experiments/row-t4-collapse-1115z-20261227/xcheck.py
    role: verifier
    note: 独立Python生再帰 (P1 census 65族・P2 B2-prime 35族・P3 spots・例外値完全一致)
  - path: research/experiments/row-t4-collapse-1115z-20261227/report.md
    role: proof
    note: 正本記録 (法則・例外構造・B2-prime修復・依存更新・電池・限界)
  - path: research/experiments/row-t4-collapse-1115z-20261227/output/audit.json
    role: data
    note: 主検証器実測値正本 (2回実行 byte-identical・sha256 f5ba005b...)
  - path: research/experiments/row-t4-collapse-1115z-20261227/output/xcheck.txt
    role: data
    note: 独立検証結果正本
  - path: research/experiments/row-t4-collapse-1115z-20261227/MANIFEST-sha256
    role: data
    note: 全成果物のsha256正本
---

# ROW-T4 COLLAPSE (行 t-4, 1-free min=2 族)

## 法則

1-free で min(X)=2, |X|>=3, sum(X)=t の任意の族 X (alleq / z0 / mixed すべて) について、
行 z=t-4 は 2トークン body (t-2,2) の行と R ∈ [0, t+(t-4)+n-2] (T-CSUM, K1312)
の全点で一致する。例外は正確に2点:

- (2,2,2)@t=6, 行2, R=8: X=1, body=0
- (2,2,2,2)@t=8, 行4, R=13: X=2, body=0

例外はいずれも alleq 族で、必要行 2k-4 がその崩壊帯の下端より下にあるケース
(alleq zstar: (2^3)→4, (2^4)→5, k>=5→2k-4=帯端そのもの) に正確に一致。
k>=5 の (2^5)..(2^10) と z0 (3,2,2)・(3,3,2) は清潔。

## K3538 antecedent (i) の修復 (B2-prime)

K3538 の仮定 (i)「A子はすべて行 s-5 で body (s-3,2) と一致 [= ZSTAR-2M(s-1)]」は
正確に上記2点で偽 (親 (3,2,2)@s7 R9, (3,2,2,2)@s9 R14)。
B2-prime: (i) を真値に差し替え、(ii) K3537 形式・(iii) engine のままでも
mex = v(R) が s=6..16 (126族)・s=17,18 (95族) の全点で成立 (bad 0)。
2例外点は mex 無害 (真値でも body 値でも同じ mex = v) で、
出版済み B2 (body 仮定) が通過した理由でもある。

依存リスト: {ZSTAR-2M(s-1), K3537, 2 GAP-2点} →
{ROW-T4 (本項目) + 2 A子記録点, K3537, 2 GAP-2記録点}。
ZSTAR-2M(s-1) (帯全体の予想) は依存から外れ、必要なのは行 t-4 の1行のみ。
最終証明では body の行 s-5 の値は K3502 2トークン閉形式 (proved) で供給できる。

## 検証

verify.js (決定的・fail-closed): X0 交叉 / R1 完全census t=6..20 (367族 12,511点・
例外正確に2点・per-t族数表明) / R2 例外構造 / R3 mex無害性オプション記録 /
R4 B2-prime 126族 bad 0 / R5 拡張95族 bad 0 / R6 TAMPER 5種全強検出。
audit 2回実行 byte-identical (sha256 f5ba005b...)。
xcheck.py (独立Python生再帰): P1 t=6..14 census (65族・両例外一致)・
P2 B2-prime s=6..12 (35族 bad 0・差分2点一致)・P3 例外値・(2^5)清潔・z0清潔。

## 限界・次課題

- ROW-T4 は予想 (t=6..20 完全)。全称証明: 低域は K3540 MASTER (proved) で自動、
  残義務は高域 R ∈ [t-3, Rm] のみ。A子は子族の行 (t-1)-3 (START RULE 領域)、
  C子は行 t-5 (K3538 の行) を踏むため足跡は下に成長する (1108z スコーピングどおり)。
- 2 A子記録点と 2 GAP-2記録点の法則化 (4点とも min=2 小族に由来)。
- B2-prime の s>=19 拡張、(ii) K3537 の全称証明 (別レーン)。

## 慣例開示

11×11 空盤 UNKNOWN 不変・verdicts 不消費・全 row adoption-pending scratch・
WIN/LOSS adjudication は chain-owner 専権・check.py/build.py 未実行。


## 拡張アドエンダム (1115z・ext.js + xcheck-ext.py)

- E1 census t=21..24: 613族 28,433点 例外 0。ROW-T4 は t=6..24 合計
  980族 40,944点で例外正確に2点のみ。alleq (2^11)・(2^12) 清潔
  (k>=5 則が k=12 まで延長)。
- E2 B2-prime (真値A子) s=19..22: 394族 bad 0・真値≠body 0点。
  s=6..22 合計 615族 bad 0。E3 body仮定B2 も s=22 まで bad 0。
- E4 GAP-2 プロファイル s=6..22: 必要点 4,776、パターン3種
  {4424, 351, 1}、Theorem U 供給外は正確に2記録点のみ
  ((3,2,2)@s7 R9・(3,3,2)@s8 R11)。s=6..16 部分は出版値 653/3042・
  {578,74,1} を正確に再現。2記録点法則は s=6..22 で安定。
- 独立検証 xcheck-ext.py: X1 t=21..22 完全 (240族 例外0)・X2 alleq 清潔・
  X3 s=19..20 (153族 bad 0)・X4 記録点必要値再現、全 PASS。
- 決定性: ext-audit.json byte-identical (sha256 4cbfceb4...)。
