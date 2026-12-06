---
id: K1726
title: "6×m 盤の非接線 7 点円の個数公式: 96 (R,b) 族・29 R 級への完全分解により NT(m)=Σ_f 2·min(w_f, m−m0_f+1) が 11 ≤ m ≤ 12500 で成立。帰着は全て手証明 (中心の半整数性 P1–P4・クリップ行=最大弦行の補題 C・行ギャップ g≤3・分岐 A/B/タイの被覆) で、top-2 弦の有限全列挙 (T=25000) が m0 ≤ 12500 の全族を尽くす。R=120250 (弦 73,63,51,35) と R=243215461450 (弦 2773,2391,1935,1331) は K1722 の 4×m 族 fam2/fam3 と同一弦プロファイル・同一閾値 (m≥69/2583)。接線成分 2(m−10) (K1724) と合わせ 6×m の 7 点円総数の閉形式。m > 12500 は fam4 型 (K0317・期待 m0=98049) 以降の新族が未処理で OPEN"
kind: proposition
date: 2026-12-06
experiment: research/experiments/six-row-nontangent-seven-point-classification-20261206/
topics: [geometry, rectangles, verification]
aliases:
- complete classification of non-tangent seven-point circles on six-row strips up to m=12500
- clip row equals unique maximum chord row (lemma C) for non-tangent 7-point circles
- row-gap bound g<=3 between maximum and second-maximum chord rows
- ninety-six (R,b) families in twenty-nine R-classes for 6xm non-tangent 7-point circles
- closed-form count NT(m)=sum 2*min(w,m-m0+1) for 11<=m<=12500
- two-stage range extension T=12000 (m<=6000, 88 families) then T=25000 (m<=12500, 96 families, old set unchanged)
- 6xm families R=120250 and R=243215461450 coincide with K1722 4xm fam2/fam3 chord profiles and thresholds
relations:
- type: extends
  target: K1724
  note: "K1724 の残課題『6 行の非接線 7 点円（行パターン 1222/2221・クリップ型）の分類』を 11 ≤ m ≤ 12500 で解決。K1724 が接線成分 2(m−10) を確定したのに対し本項は非接線成分の閉形式を確定し、両者の和として 6×m の 7 点円総数の閉形式を与える"
- type: related
  target: K1722
  note: "本項の 6×m 族 R=120250 (弦 73,63,51,35)・R=243215461450 (弦 2773,2391,1935,1331) は K1722 の 4×m クリップ族 fam2/fam3 と同一の (R,b) 円構造・同一閾値 (m≥69/2583)。寄与の定数倍の差 (4·min vs 12·min) は盤行数による配置数の差 (2 配置 vs 6 配置)。fam4 (σ=105301・クリップ最小盤 98049) は本項の範囲 (t*≤25000・m0≤12500) を超え、m > 12500 での拡張課題として接続"
- type: related
  target: K0317
  note: "8 点円の 11 型分類 (弦 300 万まで) が m > 12500 の 6×m 拡張の先行資料。fam4 型の 6×m 家族は検証済み (R=505723158638933050・d*=711142143・m0=98049・w=7253・6 配置、BigInt で閾値前後 m=98048:0 個 / 98049:12 個 / 98050:24 個を確認)。m0 ∈ (12500, 98048) に別族が存在しないことの完全性確認が次課題"
artifacts:
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/README.md
  role: proof
  note: "P1–P4・補題 C・g≤3・分岐 A/B/タイ被覆の手証明、探索設計と完全性論証、96 族・29 R 級の全表、閉形式、検証スタック、検証器バグ 4 件の正直記録、範囲と限界"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/census.js
  role: verifier
  note: "直接完全列挙 (P1–P4 ベース・(y1,y2,t1,t2)→(R,b) 重複除去・census/detail 両モード)"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/family_search.js
  role: verifier
  note: "族探索: (t*, t', g∈{1,2,3}, 分岐 A/B/タイ) の全列挙・6 行窓プロファイル・(R,b) 配置評価。T=25000 (m≤12500 を完全被覆)"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/compare2.js
  role: verifier
  note: "公式 (接線 2(m−10) + 96 族曲線) vs 直接 census の照合。m=11..290 全範囲 + 16 スポット (範囲端 m=12500 を含む) で不一致 0"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/closedform.js
  role: verifier
  note: "閉形式 c(m)=2·min(w,m−m0+1) の機械検証 (96 族・1,199,040 点で不一致 0)"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/triple_enum.py
  role: verifier
  note: "独立検証 A: パラメータ化を仮定しない全 3 点組列挙 (4 次元クロス積・完全整数演算)。m=11..20 で Node census と完全一致 → P1–P4 の実験的検証"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/scripts/pair_census.py
  role: verifier
  note: "独立検証 B: ペア法 census の独立 Python 移植。m=30,60,120,290 で Node と完全一致"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/output/families-t25000.json
  role: data
  note: "96 族の正本データ (R, b, t1, t2, w, m0, firstM, maxC, occ)"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/output/families-t25000.tsv
  role: data
  note: "同一内容の TSV (全 96 行・人間可読)"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/output/verification-log.txt
  role: data
  note: "検証の全実行ログ (T=6000/12000/25000 の単調拡張・閉形式・全照合・独立検証 A/B・陰性対照 2 種・分岐分類・K1722 対応・m≤12500 スポット照合)"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/output/triple-enum-m11-20.json
  role: data
  note: "独立検証 A の生データ (m=11..20 の接線/非接線計数)"
- path: research/experiments/six-row-nontangent-seven-point-classification-20261206/MANIFEST-sha256
  role: data
  note: "実験一式の sha256 正本"
status: computed
---

# K1726: 6 行ストリップ非接線 7 点円の完全分類 (m ≤ 12500)

## 主張

6×m 盤 (0 ≤ x ≤ m−1, 0 ≤ y ≤ 5) の非接線 7 点円 (どの水平行にも接しない・
ちょうど 7 つの盤上格子点) の個数 NT(m) は **11 ≤ m ≤ 12500 で**

```
NT(m) = Σ_{f∈F} c_f(m),  c_f(m) = 0 (m < m0_f),  2·min(w_f, m−m0_f+1) (m ≥ m0_f)
```

F は 96 個の (R, b) 族 (29 R 級)。族 f の弦プロファイルの最大弦・第2弦を
t1, t2 とすると w_f = (t1−t2)/2・m0_f = (t1+t2)/2+1。
接線成分は K1724 の 2(m−10) (11 ≤ m ≤ 4×10⁴⁰) なので、6×m の 7 点円総数は
**11 ≤ m ≤ 12500 で 2(m−10) + NT(m) 個**。

**確立は同セッションで 2 段階**: T=12000 で m ≤ 6000・88 族を先に確立し、
T=25000 に拡張して m ≤ 12500・96 族とした (追加は m0 = 7915, 9071, 9608 の
3 R 級のみ、旧 88 族の (R,b,occ,firstM) は全て不変)。

## 確立の構造 (証明と有限計算の区別)

1. **P1–P4 (手証明)**: 6×m の ≥7 点円は中心 (s/2, b/2)・r² = R/4 (s, b, R ∈ ℤ)、
   占有行の弦 t_y ∈ ℤ は t_y ≤ 2(m−1)・全弦同一パリティ、任意の 2 占有行から
   (R, b) を再構成できる。→ 直接 census の完全性。
2. **補題 C (手証明)**: 非接線 7 点円の行パターンは 2221 型で、クリップ行の弦は
   全 2 点行の弦より真に大きい (= 唯一の最大弦 t*)。
3. **g ≤ 3 (手証明)**: 最大弦行と第2弦行の行距離は g ≤ 3 (4 占有行が 6 行窓
   d-範囲 ≤ 10 に収まるため)。第2弦行は最大弦行と同側 (分岐 A) かゼロ跨ぎ
   (分岐 B) か最大弦タイ (±g 対称ペア)。
4. **完全有限列挙 (計算)**: (t*, t', g, 分岐) を T=25000 で全列挙
   (360,281,941 ペア・2 回実行で同一出力)。m ≤ 12500 の円は t* ≤ 2(m−1) ≤ 24998
   なので T=25000 が全族を尽くす。結果: 96 族・29 R 級、全て分岐 A・全て 4 占有行。
   5 占有弦プロファイル (R=2353705250・弦 1079/985/763/623/5) は存在するが
   各配置は 4 弦のみ盤に載る。
5. **閉形式 (機械検証)**: 96 族 × m=11..12500 の 1,199,040 点で c_f(m) が探索生
   データと完全一致、全族で firstM = m0。
6. **全照合 (計算)**: 公式 vs 直接 census が m=11..290 全範囲 + 16 スポット
   {323, 325, 510, 875..880, 1000, 2000, 3000, 4000, 5000, 6000, 7000, 7915,
   9071, 9608, 10000, 12500} (範囲端を含む・新 3 R 級の閾値を含む) で不一致 0。

## 96 族・29 R 級 (代表)

| R | 弦プロファイル | w | m0 | 配置数 |
|---|---|---|---|---|
| 130 | 11,9,7,3 | 1 | 11 | 4 |
| 120250 | 73,63,51,35 | 5 | 69 | 6 |
| 243215461450 | 2773,2391,1935,1331 | 191 | 2583 | 6 |
| 2715630439730 | 5741,4447,3631,29 | 647 | 5095 | 2 |
| 3683180397650 | 8399,7429,6893,5671 | 485 | 7915 | 2 |
| 4745050557050 | 6155,5401,3427,1741 | 377 | 5779 | 4 |
| 21021253750250 | 10081,8059,6827,3151 | 1011 | 9071 | 2 |
| 43180604493650 | 10291,8923,5201,875 | 684 | 9608 | 4 |

全 96 行は output/families-t25000.tsv。T=12000 段階との差分は
m0 = 7915, 9071, 9608 の 3 R 級のみ。

## 検証

9 系統 (実験 README・verification-log.txt): T=6000/12000/25000 の族集合の
単調拡張 (旧族不変・決定性 2 回同一出力)・閉形式 1,199,040 点・公式-census
全照合 (m=11..290 全範囲 + 16 スポット・範囲端 m=12500 と新 3 R 級の閾値を含む)・
独立検証 A (仮定なし 3 点列挙・m=11..20・P1–P4 の実験的検証)・独立検証 B
(Python 移植・m=30,60,120,290)・陰性対照 (a) 族除去で m=11..13 全点不一致・
陰性対照 (b) T=100 打ち切りでちょうど m=151 (R=2053490 の閾値) で不一致・
分岐分類 (96 全て分岐 A)。検証器バグ 4 件 (接線行寄与抜け・occ フィルタ・
鏡像 d 誤拾い・m<m0 クランプ忘れ) は開発中に発覚・修正、最終結果への影響なし。

## K1722 との対応

R=120250 (弦 73,63,51,35) と R=243215461450 (弦 2773,2391,1935,1331) は
K1722 の 4×m クリップ族 fam2/fam3 と同一 (R,b) 円構造・同一閾値
(m≥69/2583)。4×m では 2 配置 (4·min)、6×m では 6 配置 (12·min) と
寄与の定数倍が異なるのは盤行数の違いによる。8 点円 (K0317) の平行移動
クリップ構造が 6 行盤でもそのまま 7 点円族として現れる。

## 範囲と限界

- 公式は 11 ≤ m ≤ 12500。**m > 12500 は OPEN**: fam4 型 (σ=105301・K0317・
  期待 m0=98049) 等 t* > 25000 の新族が現いうる。fam4 型の 6×m 閾値は検証済み
  (m0=98049・R=505723158638933050)。次課題は m0 ∈ (12500, 98048) の
  完全性 (T=196096 探索・現行実装で約 2 時間・要分割実行)。
- 直接 census 照合は m ≤ 290 全範囲 + 16 スポット (範囲端を含む)。
  (290, 12500] の全中間 m は帰着の完全性 (1–3 の手証明) + T=25000 列挙に
  依存するが、新 3 R 級の閾値 7915/9071/9608 と範囲端 12500 の直接照合は
  全て一致。
- 5 占有行族 (22111 型) の不在は K1728 (mod-9 chord-window bound) により
  全称定理として確定 (任意の R, c で 6 値 R−(c+2k)² の完全平方数は高々 4 →
  7 点円の占有行は常に 4 行・2221 型)。T ≤ 25000 の計算事実から昇格。
- 11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・S2・
  全 closure class は全時点 UNKNOWN。verdict 不消費。

## 更新 (2026-12-06)

- **K1737 が本項の次課題を解決**: t* ≤ 196098 の完全列挙により m0 ≤ 98049 の
  族は 138 (R,b) 配置 (本項の 96 + 新 13 R 級・42 配置) で尽き、閉形式の厳密範囲が
  11 ≤ m ≤ 98049 に拡張。(12500, 98048] の全族は 12 R 級、m0=98049 は fam4
  (R=505723158638933050・6 配置) のみで閾値寄与 12/24 は本項の BigInt 検証値と
  完全一致。実験: research/experiments/six-row-nontangent-family-search-extension-20261206/
