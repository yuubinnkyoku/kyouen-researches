---
id: K3537
title: "UPSILON-ROW LAW: has-1 ones=1族の行t-4は(t-1,1)の行と偶数ブロック[p(t+m2'), t+z]の外側で完全一致・ブロック内はZ=t%2 vs Y1=(t+1)%2 (背景反転)・ブロック開始S=p(t+m2')は1以外の最小トークンm2'で決まる・唯一の例外(2,2,2,1)@t=7は追加1点R=t+z+1のみ・K3532 m=2証明ルートのGAP-1を埋める入力そのもの"
kind: proposition
status: conjectured
topics: [grundy, residual-games]
aliases:
  - "UPSILON-ROW LAW (2026-12-27 1039z fast lane, CONJECTURE with complete machine verification t=6..25, 1,568 families, 0 violations + independent Python cross-implementation): kappa=1 residual game H(R;X;z). Z = has-1 multiset with EXACTLY ONE 1 (ones=1), sum t, n=|Z|>=3, m2' = smallest token >=2 of Z (multiplicity counted), z = t-4, reference family Y1 = (t-1,1), p(k)=largest even <=k, comparison range Rm = t+z+n-2 (T-CSUM, K1312). LAW: row_{t-4}(Z) = row_{t-4}(Y1) at EVERY R in [0,Rm] outside the even block B={even R: p(t+m2') <= R <= t+z}; inside B, Z = t%2 and Y1 = (t+1)%2 (flipped backgrounds); odd points agree everywhere. Sole exception in t=6..25: Z=(2,2,2,1)@t=7 conforms on its block {8,10} and deviates at exactly ONE extra point R=t+z+1=11 with Z=2, Y1=1. Machine: S1 census t=6..16 all 171 ones=1 has-1 fams bad 0 (whitelisted exception load-bearing, S5) / S2 spots t=17..25 (1397 fams, child-process isolation, --max-old-space-size=3000) bad 0 / S3 TAMPER 4 variants on t=6..14 flagged 87/58/87/96 of 96 (all strong) / S4 exception detail: diffs exactly {8,10,11}, extra point exactly R=11 (2 vs 1) / S6 js-rows dump t=6..12 58 rows. xcheck.py independent Python engine: cross-check 58 rows / 1,062 points bad 0, census 171 fams bad 0, spots t=17..20 314 fams bad 0 (counts 55/66/88/105 exact match with JS audit), tamper 4/4 strong. Deterministic: verify.js and xcheck.py each run twice byte-identical. CONNECTION to K3532: the localization lemma's m=2 proof route needs the min-(m-1) A-children of 1-free X (one 2 reduced to 1) which are ALWAYS ones=1 has-1 families at row t-4 = one row below the deepest determined has-1 rows (t-1/t-2/t-3, K3523/K3529): THIS LAW IS EXACTLY THE GAP-1 INPUT; combined with K3502/K3519 closed forms for 2-token rows it gives a complete machine-explicit form of row t-4 for all ones=1 has-1 families; remaining gap for the m=2 slice of EDGE-BLOCK is row z0-2 only. PARALLEL to K3516 START RULE: there the row-s-3 block start is governed by the smallest non-1 token, here the row-t-4 even block start p(t+m2') is governed by the second-order statistic m2' — second-order statistics govern deep-row block boundaries in both 1-free and has-1 families. The block ends exactly at t+z (verified within T-CSUM bound; beyond-boundary behavior is outside this kit). ones>=2 families are NOT covered (messier, e.g. (4,1,1)@t=6 has window-adjacent and odd-point deviations; not needed for the m=2 route). 11x11 UNKNOWN; verdicts NOT consumed; all rows adoption-pending scratch; WIN/LOSS adjudication is the chain owner's exclusive right"
relations:
- type: extends
  target: K3523
  note: 行t-3 (START RULE) のさらに1行下の行t-4。K3523が決定した最深行の下を、2トークン参照族+(t-1,1)との偶数ブロック差分で完全明示
- type: related
  target: K3532
  note: 局所化補題のGAP-1 (has-1行t-4) を埋める入力そのもの。本法則+K3502/K3519でm=2 EDGE-BLOCK証明の残GAPは行z0-2のみ
- type: depends_on
  target: K1312
  note: T-CSUM tail定理 (proved)。走査範囲 R<=t+z+n-2 の完全性根拠
- type: depends_on
  target: K3502
  note: 2トークン閉形式 (proved)。(t-1,1)参照族の行t-4の明示の根拠となり、本法則との合成でones=1族の行t-4が完全機械明示可能
- type: related
  target: K3516
  note: 構造的平行: 行s-3のブロック開始は最小非1トークン、行t-4の偶数ブロック開始p(t+m2')は2番目の統計量m2'。深い行のブロック境界がsecond-order統計量に支配される構造が1-free/has-1両側で成立
- type: related
  target: K3519
  note: 2トークン族(t-1,1)自体の行構造の既知の決定結果。本法則の参照族
- type: related
  target: K3529
  note: has-1行t-3/t-2/t-1はK3529窓ラダーとK3523で決定済み。行t-4はその外挿行として本項目が初決定
artifacts:
- path: research/experiments/upsilon-row-1039z-20261227/verify.js
  role: verifier
  note: 主検証器 (S1 census/S2 spots子プロセス分離/S3 TAMPER 4種/S4例外詳細/S5 whitelist負荷/S6行dump・fail-closed・決定的)。1,568族 bad 0・改ざん4種全検知
- path: research/experiments/upsilon-row-1039z-20261227/xcheck.py
  role: verifier
  note: 独立Python実装 (エンジン交差1,062点・census 171族・spots 314族・計数完全一致)
- path: research/experiments/upsilon-row-1039z-20261227/report.md
  role: proof
  note: 正本記録 (法則・例外・K3532 GAP-1接続・機関・限界・次課題)
- path: research/experiments/upsilon-row-1039z-20261227/output/audit.json
  role: data
  note: 主検証器実測値正本 (2回実行 byte-identical)
- path: research/experiments/upsilon-row-1039z-20261227/output/js-rows.json
  role: data
  note: エンジン行dump (Python交差用58行)
- path: research/experiments/upsilon-row-1039z-20261227/MANIFEST-sha256
  role: data
  note: 全成果物のsha256正本
---
> **RENUMBER RECORD (2026-12-27 1058Z)**: 本項目は当初 K3533 として出版された
> (commit b308e387, 10:45:41Z)。並走 w37 レーンが同番号を 13d41ead (10:38:43Z,
> K3533-tracked-a28-...) で先に使用していたことが出版後に発覚したため、
> 後発出版側が番号を譲る運用 (w37 自身が K3532→K3536 で実施したのと同様) に従い
> **K3537 に改番**した。旧ファイル K3533-upsilon-row.md は改番記録として残す。
> push前のK番号空き確認はコミットメッセージの一行目走査だったため本文中の
> K番号を見落とした (教訓: 直近コミットのファイル一覧を実検査すること)。

# UPSILON-ROW LAW (行 t-4, ones=1 has-1 族)

## 法則

Z: 1をちょうど1個含むマルチセット (ones=1, has-1)、和 t、n=|Z|>=3、
m2' = 2以上の最小トークン、z=t-4。参照族 Y1=(t-1,1)。

- **ブロック外 (奇数点すべて + 偶数点 R<p(t+m2') または R>t+z): row(Z) = row(Y1) 完全一致**
- **偶数ブロック [p(t+m2'), t+z]: Z = t%2、Y1 = (t+1)%2** (背景値反転)

例外: (2,2,2,1)@t=7 のみ。ブロック{8,10}は法則通りで、追加逸脱は
R=t+z+1=11 の1点 (Z=2, Y1=1) のみ。

## 意義

1. K3532局所化補題で特定された m=2 EDGE-BLOCK 証明GAPのうち GAP-1 (has-1行t-4)
   の入力そのもの。K3502/K3519 の2トークン閉形式と合成すれば、ones=1 has-1族の
   行t-4は完全機械明示可能。残GAPは行z0-2 のみ。
2. K3516 START RULE との構造的平行: 深い行のブロック開始が second-order 統計量
   (m2') で決まる。1-free (行s-3) と has-1 (行t-4) の両側で同型構造。
3. K3523 (行t-3) の1行下として、has-1族の決定領域を実質的に1行拡張。

## 検証

t=6..25 の1,568族 (census 171 + spots 1,397) で逸脱0。TAMPER 4種全検知。
独立Python実装 (xcheck.py) でエンジン交差1,062点 bad 0・同一法則 bad 0。
決定的 (2回実行 byte-identical)。詳細は kit の report.md と audit.json。

## 限界・次課題

- 法則の適用範囲は ones=1。ones>=2 族は対象外 (より複雑、m=2ルートには不要)。
- ブロック終点 t+z は T-CSUM 境界内での観察。n=3 族では t+z = Rm-1 であり
  境界以遠は未検証。
- 次課題: (a) K3532 m=2ルートの完成: 行z0-2 (GAP-2) の定量法則化、
  (b) 法則の全称証明 (Y1の行t-4閉形式からの帰納が有望)、(c) ones>=2 族の行t-4構造。
