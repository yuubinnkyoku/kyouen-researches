# pq-param-0930z-20261219 — PQ族 (m=pq) の2変数パラメータ化と failure 領域の完全記述

2026-12-19 高速レーン 0930z セッション (claim: `research/claims/2026-12-19-0930z-pq-param-claim.md`)。
環境リセット後に同一アルゴリズムで再構築し、全数値がリセット前と一致することを確認済み。

## 概要

固定幅・q点版の failure 判定を、m = pq (p, q はともに 1 mod 4 の素数) の族で
完全に2変数 (t1, t2) = (A/B, C/D) に還元し、failure 領域の境界曲線を特定した。

成果 (詳細は proof.md):

1. **定理 TPQ1** (証明+機械検証 210/210, 拡張 10731 単位で構造検証):
   m = pq のとき |B(m)| の18点は5本の「rung」構造
   x ∈ {0, ±d1q, ±d2p, ±(c1d2+d1c2), ±|d1c2−c1d2|},
   高さ {m, c1q, c2p, |c1c2−d1d2|, c1c2+d1d2}
   (c1=A²−B², d1=2AB, c2=C²−D², d2=2CD)。u倍 (m=pqu, u は 3 mod 4 素数積)
   でも rung 数・正規化座標は不変 (u=3,7,21 で検証)。
2. **定理 TPQ2** (証明+機械検証 210/210): 正規化座標は
   (xi/m, Hi/m) = (sin θi, |cos θi|), θ ∈ {0, 2φ1, 2φ2, 2φ1+2φ2, |2φ1−2φ2|}
   (φi = arg(A+iB) 等)。W/m, D/m は (t1,t2) のみの関数 (有理関数)。
   t ↔ 1/t 不変 (正準形は t ≥ 1)。
3. **定理 W** (R0 の強化、初等証明): 任意の点集合と部分集合 S で
   span_rot(S) ≥ span(S) が点ごとに成立 (x=(u+v)/2, y=(v−u)/2)。
4. **予想 C(PQ)** (未証明、厳密検証済み): failure ⟺ 3つの対称ペア部分集合
   S(a,4) (a=1,2,3) のいずれかが witness (span = W かつ span_rot = span)。
   検証: census 210/210 (厳密整数)、乱数有理点 500/500 (うち63単位は
   brute-force 交叉検証)、float grid 14280/14280、拡張 census 10731/10731。
5. **failure 領域の境界曲線** (pqedge.py、二分 ~1e-12+閉形式一致):
   - 帯の下端: E1: tan(2φmax) = 3·tan(2φmin) ⟺ 2x4 = x3 (17スライス9桁一致)
   - 帯の上端: E2: 2x_min = x_max + x4 (s1 ≤ 0.689017)、
     E3: 2x_min = x3 (0.689017 ≤ s1 ≲ 0.81)、それ以降は killer 曲線
   - 切替点: s1x = 0.689017… (t² = (3+8√6)/25 の閉形式。
     切替条件 2−c1 = 2c1c2 が12桁で数値一致)
   - 帯の消滅点 (tip): s1 = 0.838920650 (数値)。killer 部分集合
     {(x1,h1),(x2,h2),(±x3,h3),(x4,h4)} は rung 0 を含まない最初の
     winner アーキタイプ
   - コーナー楔: 境界 2x3 = x_max (4スライス9桁一致)、s2=1 辺とは
     s1 = 2/√5 (tanα = 2) で接触
   - 小角漸近: 帯 ⟺ tan(2φ)比 ∈ [3/2, 3] ⟺ s比 ∈ 約 [1/3, 2/3]
6. **統計** (拡張 census、p<q≤2000、10731単位): failure 1635件 (15.24%)、
   すべて W ≡ 0 (mod 8) (mod 16 は 0: 805, 8: 830)。witness ペア分布
   {3,4}: 612, {2,4}: 517, {1,4}: 506。

## ファイル

- `scripts/spanmin.py` — 高速 exact min-span (extreme-pair + y-window)。自己テスト内蔵
  (乱数360ケースで brute force と一致)
- `scripts/pqkit.py` — 統合検証 (census + TPQ1 + TPQ2 + C(PQ) + 拡張 census)
  → `outputs/pqcensus.jsonl`, `outputs/pqkit.log`
- `scripts/pqedge.py` — 境界曲線の閉形式特定 (E1/E2/E3/コーナー、切替点、tip)
  → `outputs/pqedge.log`

実行方法 (キットルートから): `python3 scripts/spanmin.py && python3 scripts/pqkit.py && python3 scripts/pqedge.py`
(pqkit/pqedge はキットルートから実行すると outputs/ が正しく生成される。
Python は scripts/ を自動で import path に追加するため spanmin import はそのまま動く。
所要: spanmin 数秒、pqkit 約23秒、pqedge 約3分。Python 3 標準ライブラリのみ。)

## 決定性

pqcensus.jsonl, pqedge.log は2回実行で byte 一致を確認。pqkit.log は
内容行は決定的だが elapsed 行のみ実行時間で変動。乱数は固定シード
(20261219)。環境リセットを挟んだ再構築でも全統計値が一致した。

## エピステミック状態

- 有限計算・機械検証と定理を区別すること。TPQ1/TPQ2/定理W は証明済み、
  C(PQ) は予想 (反例なし、210+500+14280+10731 点で検証)、境界曲線の特定は
  数値的二分+閉形式一致による (曲線上の等式は9〜12桁数値一致、
  E1 ⟺ 2x4=x3 ⟺ tan比=3 などの代数的同値は手計算で確認)。
- 11×11 空盤の UNKNOWN 状態は不変。verdicts は不消費。
- check.py / build.py は未実施 (repo checkout なし。慣例開示)。
- Lean 形式化は未実施。
