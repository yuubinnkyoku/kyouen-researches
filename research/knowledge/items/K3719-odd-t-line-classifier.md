---
id: K3719
title: "odd-t ライン c=j−t の一般化分類器 (t=5,7,9、t=5,9 は新規) — 有界 band [max(b,2), b+t+1]、テント型 z0=(b+t)−|m−t| (フロア (t−1)+((b+m)%2))、j_max: (1,2) 行は t≡3(4) で (t−1)/2 に死す / t≡1(4) で永遠に alive (A_{t+2} oracle が決定、K3717)、左フロア行 (t+1)/2、m≤t で ⌊z0/2⌋+2 / m≥t+1 で +3。K3713 の c=j−7 公式の全 odd-t 一般化 + パリティ二分法の確立"
kind: empirical-law
status: needs-review
topics: [grundy, residual-games]
aliases: [odd-t line classifier, generalized K3713, parity dichotomy of line classifiers, (1,2)-row A-oracle law, bounded band tent z0]
relations:
- type: generalizes
  target: K3713
  note: "c=j−7 (t=7) の band・z0・j_max 公式を t=5, 9 に一般化 (t=7 も広グリッドで再検証)。K3713 の個別ケース (1,2)→3・左フロア→4 は (t−1)/2・(t+1)/2 に統一"
- type: related
  target: K3718
  note: "パリティ二分法の odd 側。t 偶は非有界右領域 (K3718)、t 奇は有界 band (本項)"
- type: related
  target: K3717
  note: "(1,2) 行の運命が A_{t+2} oracle で決まる: t≡3(4) → A_{t+2}≡1(4) 死 k≥(t+3)/2 → 行は (t−1)/2 で死。t≡1(4) → A_{t+2}≡3(4) alive 半直線 → 行は死なない (t=5,9 で検証済み)。K3717 の最初の大規模応用"
- type: related
  target: K3716
  note: "S_{t+1} oracle (t 奇 → t+1 偶 → dead、交互法則) が有界 band を生む、という機構仮説の S 側"
- type: related
  target: K3730
  note: "corrigendum: j_max 公式は t≡1(4) で全滅 (予測死亡行 27/27 が予測位置を超えて生存、行は K3728 の FIT フロアに安定)、band 外→PURE も (b,m)=(1,1) で偽 (m=1 は検証器で未走査)。z0 テント公式・(1,2) 行法則・t=7 は無傷。t=11 外挿も失敗し j_max 公式は実質 t=7 のみで本検証済み"
artifacts:
- path: research/experiments/cm7-lines-t47-2230z-20261228/NOTES-cm7lines.md
  role: notes
  note: odd-t 一般化分類器の陳述・パリティ二分法・機構仮説 (K3718 と共用 NOTES)
- path: research/experiments/cm7-lines-t47-2230z-20261228/verify_odd_lines.py
  role: verification
  note: t=5,7,9 検証器 (band・z0・j_max)。t=7 は K3713 公式の広グリッド再検証、t=5,9 は新規。各 4,256 セル (b≤6, m≤40, j≤18, z≤50) BAD=0 — ただし K3730 が指摘した 2 つの穴 (m=1 未走査・cap-skip) により t=5,9 の j_max 検証は空振り
- path: research/experiments/cm7-lines-t47-2230z-20261228/output/verify_odd_lines.txt
  role: output
  note: 検証ログ (ALL PASS — 空振りを含む、K3730 参照)
- path: research/experiments/cm7-lines-t47-2230z-20261228/engine.py
  role: code
  note: pin 447f639d (全キット共通 blob)
- path: research/experiments/cm7-lines-t47-2230z-20261228/MANIFEST-sha256
  role: manifest
date: 2026-12-29
scope: "(m,b,1^j) 族のライン c=j−t (セル H(m+b+2j+z−t,(m,b,1^j),z)、m≥b≥1) の t 奇 (5,7,9)。11×11 は管轄外"
evidence: "経験的法則 + 検証: t=5,7,9 各 4,256 セル (b≤6, m≤40, j≤18, z≤50) の band・z0・j_max 検証、全 BAD=0。t=7 は K3713 のホールドアウト済み公式の再検証、t=5,9 は一般化予測の中検証。(1,2) 行の A-oracle 法則 (t≡1(4) で死なない) は t=5,9 で検証グリッド内で死亡なしにより支持。engine pin 447f639d。K3730 corrigendum: t=5,9 の j_max 検証は cap-skip 空振り、z0 と t=7 は真に検証済み"
---

# odd-t ライン c=j−t の一般化分類器 (K3719・要再検討・未証明)

## 法則 (t ∈ {5,7,9})

- **band**: m ∈ [max(b,2), b+t+1]。帯外は全列 PURE (死)。
- **z0** = (b+t)−|m−t| (≥t−1 のとき)、未満なら (t−1)+((b+m)%2)。
- **j_max**:
  - (b,m)=(1,2): t≡3 (4) → (t−1)/2。t≡1 (4) → 永遠に alive。
  - m<t かつ z0=t−1: (t+1)/2。
  - m≤t: ⌊z0/2⌋+2。m≥t+1: ⌊z0/2⌋+3。

## パリティ二分法 (t=4..10 で確立)

| | t 偶 (K3718) | t 奇 (本項) |
|---|---|---|
| band | なし (右非有界) | 有界 [max(b,2), b+t+1] |
| z0 右側 | m−b−1 (増加) | テント型 (飽和 t−1) |
| fast 移行 j_f | 普遍 t | 行依存 (K3713 (g)) |
| S_{t+1} oracle | alive (t+1 奇) | dead (t+1 偶) |
| (1,2) 行の A_{t+2} | t+2 偶: k=t+1 FIT@1 のみ | t+2≡1(4): 死 / ≡3(4): alive 半直線 |

機構仮説: 境界 oracle の aliveness (K3716 交互法則・K3717) が
ラインの定性構造 (有界/非有界) を決定する。証明は今後課題
(child model: A子=(b,m−1)@j、B子=(b−1,m)@j、C子=同行 j−1@z+1、
z手 — 1 の除去は z を +1 するため C子は同ライン)。

## Corrigendum (K3730、2026-12-29)

- **j_max 公式は t≡1(4) (t=5,9) で全滅**: 予測死亡行 27/27 が予測位置を
  超えて生存。行は有限 jm で死なず K3728 (W2) の FIT フロアに安定。
  正しかったのは (1,2) 行の「t≡1(4) → 永遠に alive」のみ。
- **band 外 → PURE は (b,m)=(1,1) で偽**: m=1 行 (= A_{t+2} oracle 行) は
  検証器の m 走査 (range(2,..)) で一度も検証されていなかった。
- **検証器の 2 穴**が BAD=0 の原因: (A) m=1 未走査、(B) キャップまで
  生存する行は予測と無関係にパス (cap-skip)。t=5,9 の j_max 検証は
  空振りだった。
- **t=11 (≡3(4)) への外挿も失敗** (b=1 の 6/11 行) — j_max 公式は
  実質 t=7 のみで本検証されていた。
- **無傷**: z0 テント公式 (t=5,9,13 全行一致)、(1,2) 行の A-oracle 法則、
  t=7 全体 (b=1..6 再検証で 0 失敗、K3713 無傷)。
- 正しい j_max の一般形は K3728 (偶数行) と K3731 (奇数行 jm・フロア) に
  帰着 (座標変換 j_line = j_T − 1)。

## エピステミック定型

本項は有限グリッド上の経験的法則であり、いずれも未証明。
11×11 空盤への含意は主張しない。11×11 空盤 UNKNOWN 不変。
verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS 判定は
chain-owner 専権。check.py / build.py 未実行 (PC 到達不可、
scheduled task)。
