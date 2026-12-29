---
id: K3732
title: "K3719 ライン族 (m,b,1^j) c=j−t の修正 j_max・床法則 (全 b≥1、t 奇): t≡3(4) は全行が有限 jm で死亡し jm = min(REF_JM(t,m+b−1), max(t−1, ⌊(m+b+t−3)/2⌋ − max(0,max(m,b)−t−1)))、死亡尾 PURE((m+b+j)%2)。t≡1(4) は全行が死なず (有限窓内) FIT 床 f = max(REF_F(t,m+b−1), (m+b−t+1) − 2·max(0,max(m,b)−t)) に安定。REF_JM/REF_F は b=1 の K3728/K3731 閉形式 (m+b−1 ≤ t+1 で定義) — 参照帯では死亡指数・床とも反対角線 (m+b=const) 上を b=1 ファミリーに転写され、その先は線形閉形式。band m ≤ b+t+1 (m=b+t+2 は全列 PURE) は両パリティ共通。K3730 corrigendum の完了形 (正しい j_max 一般形の全 b 拡張)"
kind: empirical-law
status: holdout-verified
topics: [grundy, residual-games]
aliases: [line family corrected j_max, anti-diagonal transfer, all-b line classifier, line family FIT floor, K3719 replacement law]
relations:
- type: corrects-and-completes
  target: K3719
  note: "K3730 が反証した j_max 公式の正しい一般形を全 b で与える。t≡1(4) で行が死なないこと (K3730 の b=1 結果) の全 b 拡張、t≡3(4) の死亡指数の全 b 閉形式。band 主張 [max(b,2), b+t+1] は両パリティで生存"
- type: depends_on
  target: K3728
  note: "REF_JM 偶数行 (s≡0(4) 死亡 jmT = s/2+2⌊(m'+1)/4⌋−[m'==s]) と REF_F 偶数行 (W2 床 f = s/2−2⌊(m'+1)/4⌋) の b=1 閉形式が参照帯の転写先"
- type: depends_on
  target: K3731
  note: "REF_JM 奇数行 (jmT = ⌊(s+m')/2⌋−[m'≡1(4)]) と REF_F 奇数行 (f = (s−m'+3)/2 (m'≡1(4)) / (s−m'+1)/2 (m'≡3(4))) が参照帯の転写先。ライン座標は j_line = jmT−1"
- type: related
  target: K3730
  note: "K3730 が予言した「正しい一般形は K3728/K3731 の jm/f 公式に帰着」の全 b 完了形。t=11 外挿失敗の説明: K3719 公式は参照帯の b=1 値の再フィットで、第二分枝 (線形) を欠いていた"
artifacts:
- path: research/experiments/cm7-linefamily-0045z-20261229/verify_line_family.py
  role: verifier
  note: LAW-D (t=7,11 fit + 15,19 ホールドアウト・318 行) と LAW-F (t=5,9 fit + 13,17 ホールドアウト・274 行) の全行検証、BAD=0
- path: research/experiments/cm7-linefamily-0045z-20261229/spot_checks.py
  role: verifier
  note: b=7,8 ホールドアウト (死亡 45 行・床 49 行)、対称半区 m<b 6 エントリ、zmax=90 での床再検証 3、全 BAD=0
- path: research/experiments/cm7-linefamily-0045z-20261229/probe_bge2.py
  role: data
  note: 発見プローブ (t=5..13, b=1..6 行プロファイル・反対角線構造の発見)
- path: research/experiments/cm7-linefamily-0045z-20261229/probe_floor_bge2.py
  role: data
  note: 床プローブ (t=5,9, b=1..4、FIT 形式と反対角線転写の発見)
- path: research/experiments/cm7-linefamily-0045z-20261229/NOTES.md
  role: notes
  note: 法則の正確な陳述・piecewise 読み・導出ノート・エピステミック定型
- path: research/experiments/cm7-linefamily-0045z-20261229/MANIFEST-sha256
  role: manifest
date: 2026-12-29
scope: "(m,b,1^j) 族のライン c=j−t (セル H(m+b+2j+z−t,(m,b,1^j),z)、m≥b≥1) の t 奇 {5,7,9,11,13,15,17,19}、b≤8。11×11 は管轄外"
evidence: "経験的法則 + 検証: LAW-D 318 行 (t=7,11,15,19、b≤6/4) + b=7,8 スポット 45 行、LAW-F 274 行 (t=5,9,13,17) + b=7,8 スポット 49 行、対称半区 6、zmax=90 再検証 3、band チェック全 t。全 BAD=0。fit グリッド (t=7,11 / 5,9) とホールドアウト (t=15,19 / 13,17、b=7,8) を分離。engine pin 447f639d"
---

# K3719 ライン族の修正 j_max・床法則 (K3732・全 b・未証明)

セル H(m+b+2j+z−t, (m,b,1^j), z)、m≥b≥1、t 奇。K3730 が K3719 の
j_max 公式を反証した (t≡1(4) 全滅・t=11 外挿失敗) のを受け、
**全 b** に対する正しい死亡指数・床の閉形式を確立した。
K3728/K3731 は b=1 (T_s ファミリー) のみ、K3730 は b=1 の反証のみ。

## 法則

**band (両パリティ共通)**: m ≤ b+t+1。m = b+t+2 は全列 PURE。

**LAW-D (t≡3(4))**: 全行が有限 jm で死亡する。

    jm(t,b,m) = min( REF_JM(t, m+b−1),
                     max(t−1, ⌊(m+b+t−3)/2⌋ − max(0, max(m,b)−t−1)) )

REF_JM(t, m') は b=1 行 m' の死亡指数 (K3728 偶数行 / K3731 奇数行、
ライン座標 j_line = jmT−1) で m' ≤ t+1 で定義 (外は +∞)。
REF_JM ≤ t−1 ≤ 第二分枝なので、実質 piecewise:

- **m+b ≤ t+2 (参照帯)**: jm = REF_JM(t, m+b−1)。死亡指数は
  **反対角線 (m+b=const) 上で一定**で、b=1 ファミリーの閉形式に転写される。
- **m+b > t+2**: jm = max(t−1, ⌊(m+b+t−3)/2⌋ − max(0, max(m,b)−t−1))。
  帯端から: m=b+t+1 → t−1、m=b+t → t−1、m=b+t−1 → t (b≥2)。

死亡尾: j > jm の列は PURE((m+b+j)%2)。

**LAW-F (t≡1(4))**: 全行が (有限窓内で) 死なず、FIT 床に安定する。

    f(t,b,m) = max( REF_F(t, m+b−1),
                    (m+b−t+1) − 2·max(0, max(m,b)−t) )

REF_F(t, m') は b=1 床 (K3728 W2 偶数行 / K3731 奇数行、s=t+1) で
m' ≤ t+1 で定義 (外は −∞)。大 j で列は FIT@f:
(1^σ)@z<f、2@z=f、σ@z>f、σ=(m+b+j)%2。参照帯では f = REF_F
(反対角線転写)、第二分枝が上回るとそちらが支配。

**対称性**: (m,b,1^j) = (b,m,1^j) (engine はトークンを sort する) より
jm(t,b,m)=jm(t,m,b)。法則の max(m,b) 形式はこれと整合。

## 検証 (engine pin 447f639d、全 BAD=0)

- LAW-D: t=7 (54 行), 11 (78), **15 (102), 19 (84, b≤4) はホールドアウト**。
  b=7,8 スポット (t=7: 16 行, t=11: 29 行)。死亡尾の遠方 (jm+6) PURE チェック。
- LAW-F: t=5 (42 行), 9 (66), **13 (90), 17 (76, b≤4) はホールドアウト**。
  b=7,8 スポット (t=9: 20 行, t=13: 29 行)。zmax=90 での床再検証。
- band: m=b+t+2 が j=0..8 で全列 PURE (全 t・両パリティ)。
- 対称半区 (m<b) 6 エントリ。
- 窓: j ≤ min(30, t+11)、z ≤ 50 (スポット 90)。

## K3719 の失敗の構造的説明

K3719 の j_max 公式 (⌊z0/2⌋+2/+3) は参照帯の b=1 値を z0 経由で
再フィットしたもので、(1) 反対角線転写 (m+b への依存) を b≥2 で
欠き、(2) 参照帯外の第二分枝 (線形項) を完全に欠いていた。
そのため t≡1(4) (死なない) で全滅し、t≡3(4) でも t=7 以外の
第二分枝領域 (t=11 の 6/11 行) で外挿に失敗した。

## エピステミック定型

本項は有限グリッド上の経験法則であり未証明。「行が死なない」は
有限窓 (j≤30) 内の観測。pinned engine model 447f639d 内。
11×11 空盤への含意は主張しない。11×11 空盤 UNKNOWN 不変。
verdicts 不消費。全行 adoption-pending scratch。WIN/LOSS 判定は
chain-owner 専権。check.py / build.py 未実行 (PC 到達不可、
scheduled task)。

## 次課題

- 反対角線転写の証明 (合同 R 帰納: A子=(b,m−1)@j、B子=(b−1,m)@j、
  C子=同行 j−1@z+1、z手 — b を 1 ずつ m に移す変換で列値がどう保存
  されるか)。
- 参照帯外の値 map (窓内の完全な値形式族) — K3729 atlas との接続。
- z0 (j=0 の頭) の全 b 公式 (K3730 [C2] は b=1 のみ検証)。

## 進捗メモ (2026-12-29 01h fastlane addendum)

- 次課題 1 (反対角線転写の証明): **値レベルの strict zone (m+b ≤ t+1、
  全 j) は定理化された**。ルート 1: K3733 (j≥1 構造定理) + K3734
  (系 G: ゲート閉形式の全称化)。ルート 2: K3736 (定理 T: パイル併合
  定理 C で j=0 ゲートを s=a として閉じる)。2 つの独立ルートで一致
  (K3736 TRANS 780,450 セル BAD=0)。境界 m+b=t+2 での値転写の失敗は
  K3733-DELTA のとおりで、LAW-D/LAW-F の PURE/FIT 構造転写には影響なし。
- 次課題 3 (z0 全 b 公式): 深部行 m+b+2j ≤ t は K3736 定理 C* の系で
  完全閉形式化 (全 j。値プロファイル = 2·[R奇] 交互列 → S mod 2 定数、
  S=m+b+j、R=m+b+2j+z−t)。参照帯の境界行 (m+b = t+1, t+2) の b≥2
  クラスは K3736 定理 W で uniform だが、その値は未解決 (K3736 次課題)。
