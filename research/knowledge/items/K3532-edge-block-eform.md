---
id: K3532
title: "EDGE-BLOCK/E-FORM: 1-free族のband端行 z0-1=s-2m-1 の完全明示形 (mixed: 遠方2ブロック[q(s),E_X]のsuffix欠落のみ・E_X=q(s-m+m2)・例外線(w+1,w^k) w奇k偶はq(s+2)・tail値s%2・d>=1=ZSTAR-2M sharpness精密化・Z0/2トークン無欠落・全等族除外)・局所化補題で証明GAPを{has-1行t-4, 行z0-2}に特定"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "EDGE-BLOCK/E-FORM (2026-12-27 1021z fast lane, CONJECTURE with complete machine verification s<=18 (344 fams of mixed+z0+two with z>=0; 367 total incl alleq) + spots s<=46 + 3-token sweep s<=26 + exception-line battery s<=46 + independent Python cross-implementation): kappa=1 residual game H(R;X;z), 1-free X, m=min(X), s=sum(X), m2=second-smallest token of X (multiplicity counted), z0=s-2m, EDGE ROW z0-1=s-2m-1, body Y=(s-m,m), q(k)=largest odd<=k, end=2s-2m-1. (R1) BODY-EDGE FORM: body row z0-1 far-2s = exactly the odd R in [q(s), end] (contiguous, flush at both ends; derivable from K3502; machine 56 (s,m) pairs s<=18). (R2) EDGE-BLOCK LAW (mixed class): X's edge row = body row EVERYWHERE EXCEPT the truncated far-2 tail (E_X, end] at odd R, where X=s%2 (the far background value) and Y=2; X's far-2 block = exactly the odd [q(s), E_X] (contiguous, nonempty since m2>=m, E_X<=end-2). Deficit d=(end-E_X)/2>=1 for ALL mixed: the first failing row below the collapse band fails at exactly d consecutive odd tail points and nowhere else — sharpens K3513(5) (S3 census '1-5 failing points', data-only) into a complete law and sharpens ZSTAR-2M's sharpness statement. (R3) E-FORM: E_X=q(s-m+m2) for all mixed EXCEPT the exceptional line X=(w+1,w^k), w odd, k even (k>=4; k=2 is the Z0-form (w+1,w,w)), where E_X=q(s+2). Census exceptions s<=26: (4,3^4)@s16, (4,3^6)@s22, (6,5^4)@s26; prediction confirmed to s<=46: (4,3^8)@28, (6,5^6)@36, (8,7^4)@36, (10,9^4)@46 all E=q(s+2); controls (4,3^5)@19, (4,3^9)@31, (6,5^5)@31, (5,4^4)@21, (5,4^6)@29, (7,6^4)@31, (9,8^4)@41 all base law. Non-exception equivalent: d=floor((s-m-m2)/2). E_X is m-INDEPENDENT: depends only on the head X\\{one min token} (E=q(sum(head)+min(head)) since s-m=sum(head), m2=min(head) when mult(m)=1; for mult(m)>=2 the head keeps an m and m2=m — the formula q(s-m+m2) covers both). (R4) Z0-forms and 2-token families: edge row = body row exactly (d=0, zstar=0 class, consistent with K3513 Z0-CLASSIFICATION). (R5) all-equal families: the law does NOT extend (e.g. (3,3,3) has NO far-2s, (2,2,2,2,2) has far-2s beyond end); data-only, 21 violations s<=12 recorded in kit. (R6) BOUNDARY: row z0-2=s-2m-2 is already disorderly (scattered near-window 0-vs-1 deviations vs body, last-2 off the E-form; 10-family probe) — z0-1 is the UNIQUE clean row below the band, the natural single entry point into sub-band structure. LOCALIZATION LEMMA (hand, unconditional): the mex at row z0-1 of X decomposes into (i) min-m A-children (reduce a token >m): sum s-1, min m, and row z0-1 EQUALS their own band edge z0'=(s-1)-2m, so their values = their 2-token bodies IF ZSTAR-2M holds at sum s-1; (ii) min-(m-1) A-children (reduce a min token): sum s-1, min m-1, sitting 2 rows below their own band edge (z0''-2 with z0''=(s-1)-2(m-1)); (iii) the C-child 1 XOR H(R-1;X;z0-2), i.e. row z0-2 of X itself. For m=2, class (ii) = has-1 families of sum t=s-1 at row t-4, exactly ONE ROW BELOW the deepest determined has-1 rows (t-1/t-2/t-3, K3523/K3529): the proof gap for the m=2 slice of EDGE-BLOCK is EXACTLY the pair {has-1 rows t-4, row z0-2 of X}. Machine: S1 56 pairs bad 0 / S2 census s=4..18 344 fams bad 0 (mixed 280 + z0 8 + two 56; K3513's 367 = 280+8+64+15 reconciled, the 8 two-token equal pairs (m,m) have z0-1<0 and no edge row) / S3 27 spots s<=46 bad 0 / S4 221 3-token fams s<=26 bad 0 / S5 exception-line (w+1,w^k) w<=9 s<=46 35 fams bad 0; TAMPER 8/8 detected (E+2/E-2 shift, no-truncation, tail-value flip, mixed-law-on-Z0, mixed-law-on-alleq, exception-line removal, exception-line w-even); deterministic byte-identical audit sha256 72d67a58...; xcheck.py independent Python engine cross 240 rows / 8,633 pts bad 0, law s<=12 complete 58 fams bad 0, 18 spots bad 0, classification counts exact match with K3513 census (mixed 280 / z0 8 / two 64 / alleq 15). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
- type: extends
  target: K3513
  note: (5) band端構造 (S3 census「1-5点失敗」data-only) を完全法則化 (失敗点=遠方2ブロックのsuffix・値s%2・その他完全一致・E_X閉形式)。ZSTAR-2M sharpnessの精密化 (最初の失敗行はtail点でのみ必ず崩れる・d>=1)
- type: related
  target: K3512
  note: E3b mixed版の証明ルートとして指摘されたband端逸脱の正体が完全明示形に。zstar=0族の誤記訂正 (ERRATUM #2) とも整合 (Z0-formはd=0)
- type: depends_on
  target: K3502
  note: 2トークン閉形式 (proved)。R1 (body行の遠方2ブロック) の導出根拠・band内子族値の正体
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。行比較の R<=s+z+n-2 完全性の根拠 (走査範囲の妥当性)
- type: related
  target: K3516
  note: 構造的対比: has-1族のband端開始は「1以外の最小トークン」、1-free族のband端ブロック終点E_Xは「2番目に小さいトークンm2」で決まる (両者ともsecond-order統計量がband端を支配)
- type: related
  target: K3523
  note: m=2証明ルートのGAP-1はhas-1族の行t-4 (K3523の行t-3のさらに1行下)。局所化補題で特定
- type: related
  target: K3529
  note: 窓ラダー W2 (1-free H(z+2;X;z)=0, z<=s-3) は本法則の窓部分 (X=Y=0 at R=z+2) と整合。本項目はK3529のOPEN一覧「1-free band (K3513)」のband端行スライスに相当 (band内行ではない)
- type: related
  target: K3511
  note: 無重複確認: K3511 far-2個数規則はpre-merge行 z=s の話、本項目はband下限のさらに下の行 z0-1。far-2という語の対象が異なる
artifacts:
- path: research/experiments/edge-block-eform-1021z-20261227/verify.js
  role: verifier
  note: 主検証器 (S1-S5・TAMPER 8種・子プロセス分離・fail-closed・決定的)。全電池 bad 0・改ざん8種全検知
- path: research/experiments/edge-block-eform-1021z-20261227/xcheck.py
  role: verifier
  note: 独立Python実装 (エンジン交差8,633点・法則s<=12完全・スポット・分類計数 K3513一致)
- path: research/experiments/edge-block-eform-1021z-20261227/report.md
  role: proof
  note: 正本記録 (R1-R6・E-FORM・例外線・局所化補題 (手)・z0-2境界観察・機関・限界・次課題)
- path: research/experiments/edge-block-eform-1021z-20261227/output/audit.json
  role: data
  note: 主検証器実測値正本 (2回実行 byte-identical・sha256 72d67a58...)
- path: research/experiments/edge-block-eform-1021z-20261227/output/xcheck.json
  role: data
  note: 独立検証結果正本
- path: research/experiments/edge-block-eform-1021z-20261227/output/js-rows.json
  role: data
  note: エンジン交差用JS行dump (240行)
- path: research/experiments/edge-block-eform-1021z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (出版ピン sha256 865b2f71... とbyte一致)
- path: research/experiments/edge-block-eform-1021z-20261227/vtoken.js
  role: verifier
  note: K0832単一トークン閉形式の転写 (出版ピン sha256 0be18a3d... とbyte一致)
- path: research/experiments/edge-block-eform-1021z-20261227/cf.js
  role: verifier
  note: K3509全1族CFの転写 (出版ピン sha256 cc006de0... とbyte一致)
- path: research/experiments/edge-block-eform-1021z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/log/2026-12-27-edge-block-eform.md
  role: log
  note: 実行記録 (発見経緯・E-FORM探索・例外線特定・K番号重複観察・次課題)
scope: >-
  κ=1残余ゲームH(R;X;z)の1-free族の崩壊band [zstar=s-2m, s] (K3513 ZSTAR-2M)
  の直下の行 z0-1=s-2m-1 (band端行) の完全構造。(1) BODY-EDGE FORM: body
  (s-m,m) の遠方2ブロック [q(s), 2s-2m-1]。(2) EDGE-BLOCK LAW: mixed族の
  band端行はbody行と遠方2ブロックのsuffix欠落 (E_X, 2s-2m-1] (奇数・値s%2)
  のみで一致、他は完全一致。d>=1 は全mixedで成立。(3) E-FORM閉形式:
  E_X=q(s-m+m2)・例外線 (w+1,w^k) w奇k偶は q(s+2)・E_Xのm独立性。(4) Z0・
  2トークンは無欠落 (d=0)。(5) 全等族は除外 (データ記録)。(6) z0-2行は
  すでに乱雑 (境界観察)。局所化補題 (手) で m=2 証明のGAPを {has-1行t-4,
  行z0-2} に特定。s<=18完全 + s<=46スポット + Python独立実装。全称証明は
  次課題。標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  機関: engine.js は出版済み実装 (sha256 865b2f71... byte一致)。電池
  (node・子プロセス分離・決定的・fail-closed): S1 body form 56対 bad 0。
  S2 census s=4..18: mixed 280 + z0 8 + two 56 = 344族 bad 0 (z0-1<0の
  2トークン等値対8族は対象外・K3513のtwo 64=56+8と整合・alleq 15族は
  S2cでデータのみ)。S3 spots 27族 s<=46 bad 0 (min 2..7・例外線6族・
  対照7族込み)。S4 3トークンsweep m=2..6, s<=26, 221族 bad 0。S5 例外線
  battery (w+1,w^k) w<=9 s<=46 35族 bad 0。TAMPER 8種全検知 (T1 E+2
  292違反・T2 E-2 398・T3 無欠落1381・T4 tail反転617・T5 Z0誤適用26・
  T6 alleq誤適用47・T7 例外線除去2・T8 w偶6)。決定性: audit.json 2回実行
  byte-identical (sha256 72d67a58...)。独立検証: xcheck.py (Python別
  コードパス) エンジン交差 240行8,633点 bad 0・法則 s<=12完全58族 bad 0・
  スポット18族 bad 0・分類計数 s<=18 が K3513 census と完全一致 (280/8/
  64/15)。行比較は R<=s+z+n-2 (K1312 T-CSUM慣例)。check.py/build.py
  未実行 (慣例開示)。
---
