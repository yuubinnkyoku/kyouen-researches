---
id: K3514
title: "BAND-M1: has-1非全1族の行s-2崩壊 (m=1のZSTAR-2M)・全1族の行s-2単一逸脱法則 (PROVED・K3509 CF×K3502 body_1ゾーン比較)・has-1 Z0分類 ((2,1,1),(2,2,1)のみ)・PM-EXACT帰着 (lad1_0のL1/far-zone手証明で条件付き全称化)"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "BAND-M1 (2026-12-27 0445z; CONJECTURE with complete machine verification s=4..18, 1,193 has-1 non-all-ones families, complete per X): every has-1 non-all-ones family X satisfies H(R;X;s-2)=H(R;(s-1,1);s-2)=lad1_1(s-2,s-1,R) and H(R;X;s-1)=H(R;(s-1,1);s-1)=lad1_0(s-1,s-1,R) for ALL R. The row s-1 collapse for s<=14 was K3512's observation (there stated as: has-1 fails at row s-1 exactly on the all-ones); this kit extends it complete to s<=18 and identifies the common rows with the PROVED K3502 body_1 ladder rows d=1/d=0 (explicit zone forms from K3503 Theorem 8; transcription cross vs engine x<=40 bad 0). UNIFIED BAND: every non-all-ones family collapses to (s-m,m) on rows [s-2,s] — m>=2 (1-free): K3512 E3b (s<=14) + K3513 zstar (s<=18) + B4 direct (s=15..18); m=1 (has-1): this kit. Exactly the m=1 instance of K3513 ZSTAR-2M (zstar=s-2m=s-2). The band boundary class is exactly the all-ones. ALL-ONES ROW-(s-2) SINGLE-DEVIATION LAW (hand, PROVED): for every k>=3, X=(1^k) vs Y=(k-1,1) at row z=k-2 deviate at EXACTLY ONE R — k odd -> R=k+1 (H_X=0, H_Y=1); k even -> R=k+3 (H_X=2, H_Y=0) — by zone-by-zone comparison of the two PROVED closed forms (K3509 CF k-branches vs K3502 body_1 lad1_1; both parities + k=3 direct); k=2 trivial (X=Y). Machine guard k=3..40 window cap+20. HAS-1 Z0 CLASSIFICATION (CONJECTURE, complete s=4..18, n>=3, all rows z=0..s): full-fiber collapse to (s-1,1) holds EXACTLY for (2,1,1)@s=4 and (2,2,1)@s=5 (two sporadic whole-fiber identities), complementing K3513's 1-free Z0-CLASSIFICATION (8 Z0-forms). HAS-1 PM-EXACT REDUCTION (hand, CONDITIONAL THEOREM): lad1_0 satisfies K3511's L1(s) for ALL s (two parity cases, hand) and the far-zone no-2 condition for ALL s (two parity cases, hand: s even -> rho(t)=0 for all even t>=s+1; s odd -> rho(t)=1 for all t>=s); hence by K3511 Theorems N/F/G (hand-proved, conditional on MERGE-GENERAL at sum s-1), the row s of the ENTIRE has-1 non-all-ones class equals PM(s,R) EXACTLY (K=0, no far-2s) for every s, conditional only on (i) row s-1 collapse (machine s<=18) and (ii) MERGE-GENERAL at sum s-1 (machine s<=19 via K3510 Scope Theorem). This localizes K3510 PM-EXACT-IF-1's has-1 non-all-ones class to two finitely-verified conjectures, and gives K3511's descent program explicit closed-form anchors at every level for the has-1 class (row s-j of (s-1,1) is the body_1 row d=j: ladder d=0,1 / band d=2 / beyond d>=3, all proved). Machine: 211,698 pts bad 0, tamper 4/4 detected, deterministic byte-identical audit || ADDENDUM (2026-12-27 1030z, K3529): the row-(s-1) and row-(s-2) collapse of BAND-M1 is now PROVED UNIVERSALLY (K3529 Theorem B: explicit closed forms for both rows of every non-all-ones has-1 family, assembled from K3519 Theorem U + K3523 Theorem J + unconditional lemma vii + K3529 Theorem S; no new induction beyond the ladder's own z-induction). The all-ones row-(s-2) single-deviation two-form law is confirmed as the only deviation. The Z0 classification remains conjectural."
relations:
- type: related
  target: K3529
  note: 行s-1/s-2崩壊が全称でproved (Theorem B・明示閉形式)。本項目のs<=18機械確認を全称版が置き換え。Z0分類は予想のまま
- type: extends
  target: K3512
  note: 1-free band (行s-1/s-2) のhas-1側補完。K3512のhas-1行s-1観測 (s≤14) をs=4..18完全に拡張し共通行をlad1_0と特定。全1族の行s-1単一逸脱 (R=s+2・PROVED) に対し行s-2単一逸脱 (R=k+1/k+3・PROVED) を追加
- type: extends
  target: K3513
  note: ZSTAR-2Mのm=1場合 (has-1非全1族・zstar=s-2) をs=4..18完全検証。Z0-CLASSIFICATIONのhas-1側補完 (全ファイバー同一性は(2,1,1),(2,2,1)の2族のみ)
- type: depends_on
  target: K3509
  note: 全1族CF (proved)。単一逸脱法則のX側。B0交叉 (k≤14 bad 0)
- type: depends_on
  target: K3502
  note: 全y≥1の2トークン閉形式 (proved)。単一逸脱法則のY側 (body_1 lad1_1) とBAND-M1共通行の正体 (lad1_0/lad1_1)。転写をx=3..40で機関照合
- type: depends_on
  target: K3511
  note: 還元定理N/F/G (手証明済み) とL1(s)制約・far-zone特性化をPM-EXACT帰着に使用。2形法則 (行s-1) の行s-2対応物が単一逸脱法則
- type: depends_on
  target: K3503
  note: 定理8 (y=1/y=2ラダー行の記述子レベル全称証明) の明示ゾーン形がlad1_0/lad1_1の正本
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。行比較のR<=s+z+n-2完全性規約の根拠 (B6がcap+40超出しで補強)
- type: related
  target: K3510
  note: PM-EXACT-IF-1 (m=1特殊例) のhas-1非全1クラス版を条件付き定理化 (残る予想は行s-1崩壊とMERGE-GENERAL at s-1の2つのみ)
artifacts:
- path: research/experiments/band-m1-has1-0445z-20261227/verify.js
  role: verifier
  note: 主検証器 (B0-B7+TAMPER・fail-closed・決定的)。211,698点 bad 0・改ざん4種全検知
- path: research/experiments/band-m1-has1-0445z-20261227/report.md
  role: proof
  note: 正本記録 (単一逸脱法則のゾーン比較証明・lad1_0のL1/far-zone手証明・限界)
- path: research/experiments/band-m1-has1-0445z-20261227/output/audit.json
  role: data
  note: 実測値正本 (ALL-PASS・2回実行byte-identical・sha256 5dbdce7f...)
- path: research/experiments/band-m1-has1-0445z-20261227/engine.js
  role: verifier
  note: 生残余エンジン (公開キットとsha256一致 865b2f71...)
- path: research/experiments/band-m1-has1-0445z-20261227/vtoken.js
  role: verifier
  note: K0832単一トークン閉形式vの転写 (公開キットとsha256一致 0be18a3d...)
- path: research/experiments/band-m1-has1-0445z-20261227/cf.js
  role: verifier
  note: K3509全1族CF (公開キットとsha256一致 cc006de0...)
- path: research/experiments/band-m1-has1-0445z-20261227/MANIFEST-sha256
  role: data
  note: kit全ファイルのsha256正本
- path: research/log/2026-12-27-band-m1-has1.md
  role: log
  note: 実行記録 (has-1行s-2スキャン再実行からの発見経緯・T2検出論理の初期バグと修正・教訓)
scope: >-
  κ=1残余ゲームH(R;X;z)のhas-1 (min=1) 族周辺の増分4点。
  (1) BAND-M1: has-1非全1族の行s-2崩壊 (s=4..18完全・1,193族・予想) と
  行s-1崩壊のs=4..18完全拡張、共通行のK3502 body_1ラダー行 (proved) との
  同一視。1-free (K3512/K3513) と合わせた統一band命題
  「全1族でない全ての族は行[s-2,s]で(s-m,m)に崩壊」、ZSTAR-2Mのm=1場合。
  (2) 全1族の行s-2単一逸脱法則 (k奇R=k+1・0/1、k偶R=k+3・2/0):
  K3509 CFとK3502 body_1のゾーン比較でPROVED (機械ガードk=3..40)。
  (3) has-1 Z0分類: 全ファイバー同一性は(2,1,1)@4・(2,2,1)@5の2族のみ
  (s=4..18完全・予想)。K3513 Z0-CLASSIFICATIONのhas-1側補完。
  (4) PM-EXACT帰着: lad1_0のL1(s)・far-zone無2条件の全s手証明 (2パリティ
  場合分け×2) により、has-1非全1族全体の行s=PM正確成立が、行s-1崩壊
  (機械s≤18) とMERGE-GENERAL at s-1 (機械s≤19) のみを条件とする
  条件付き全称定理になった。K3511降下プログラムのhas-1クラスが明示的
  閉形式に落着。標準11×11の空盤・二石rootは範囲外かつUNKNOWNのまま。
evidence: >-
  電池 (node・決定的・fail-closed・2回実行でaudit JSON byte-identical):
  B0: 転写交叉 (v・CF・lad1_0 x=2..40・lad1_1 x=3..40 vs 機関) 20,337点
  bad 0。B1: BAND-M1行s-2・has-1非全1族s=4..18全1,193族 (自明2トークン15+
  非自明n≥3 1,178)・X vs Y=(s-1,1) vs lad1_1両方 bad 0 (41,047点)。
  B2: 全1族単一逸脱k=3..40・窓cap+20・位置値予測一致・CF交叉・lad交叉・
  cap超出し逸脱0 (3,097点 bad 0)。B3: 行s-1・同族集合・vs Y vs lad1_0
  bad 0 (42,240点)。B4: 1-free行s-2・s=15..18全246族 vs (s-m,m) bad 0
  (8,553点)。B5: has-1 Z0分類・n≥3全1,178族・全行z=0..s完全・
  全ファイバー集合={(2,1,1)@4,(2,2,1)@5}一致 (6,850点)。B6: cap+40
  超出しスポット s=4..16 n≥3 逸脱0 (46,141点)。B7: 行s=PM正確
  (K=0) s=4..18 bad 0 (43,433点)。TAMPER 4/4検知 (T1全1族崩壊誤主張15逸脱・
  T2誤位置k+2/k+4で18/18一致なし=誤法則反証・T3負モジュロバグlad 190不一致・
  T4行s-3全面崩壊誤主張171族失敗)。総計211,698点 bad 0。
