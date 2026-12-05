---
id: K1677
title: "4×m・q=7 盤の極大安全配置の最小サイズ μ(4,10)=21・μ(4,11)=22・μ(4,12)=23 の決定 — 行下限なし全タプル構成のプロファイル別2固定行探索で Σ=18..20 / 18..21 / 18..22 の全 14 レベルを完全排除（59,651,258 ペア・unknown 0）。q=7 の μ 表は m=7..15 全確定。追試(2026-12-05): μレベル全数センサス m=7..12 → 144/6/28/12/16/20 件・D2 オービット分解で「witness 数は census ではない」限界を全 μ決定済み m で閉鎖"
kind: proposition
date: 2026-12-04
experiment: research/experiments/four-row-q7-mu410-412-decided-20261204/
topics: [rectangles, maximal-safe, variants]
aliases: [mu four-row q7 m10 m11 m12, 極大安全配置最小サイズ 4行q7 m=10..12, μ(4,10) μ(4,11) μ(4,12) q7, μレベル センサス 4行q7]
relations:
- type: extends
  target: K1676
  note: "K1672〜K1676 のプロファイル別2固定行探索（探索核心不変）の q=7 移植。変更点3つのみ: カタログ閾値 ≥7 点（8点局部円 C_t の m−3 個のみ・7点円不存在・incidences ≤ 2 を calib で再導出）、円ブロック条件 6 石、行キャップ 6。q=7 には per-A 排除による行下限が存在しないため構成列挙は行下限なしの全タプル ai∈[0,6] に一般化（0/1石行も走査・外側行角セルは需要機構で自動 quickfail）"
- type: depends_on
  target: K1662
  note: "下界開始 Σ=18 の正当化（q=7 計数下界定理 v(10)=v(11)=v(12)=18・証明+機械検証済み）と q=7 m=7..9 の確定値 18,18,20。本項で m=10..12 セルを 21,22,23 に確定し q=7 の μ 表を m=7..15 で完結"
- type: depends_on
  target: K0317
  note: "8点局部円カタログ（m−3 個）。本実験の円生成は m=7..15 census と完全一致、m=10,11,12 は独立 Fraction 外接円カタログと点集合として完全一致（7, 8, 9 円）"
- type: related
  target: K1177
  note: "witness band の上界更新: m=11 の旧上界 23 を 22 に、m=10 の 23 を 21 に更新。m=12 は上界 23 が K1177 witness のままで下界のみ本項が新規に上げて確定"
- type: related
  target: K1182
  note: "m≥13 は全極大が満容量 24 石 → μ=24。本項の完了により q=7 の μ(4,m) は m=7..15 が 18,18,20,21,22,23,24 で全 m≥7 が確定"
- type: related
  target: K1641
  note: "本項の完了により 4×m μ表の残る未確定は q=5 の m≥12 のみ"
- type: related
  target: K1657
  note: "q=8 は閉形式 min(3m+3, m+17, 28) で完結済み。q=7 は 8点局部円が m−3 個と線形で計数議論が閉じないため本項のような有限完全排除が必要だった対比"
artifacts:
- path: research/experiments/four-row-q7-mu410-412-decided-20261204/README.md
  role: proof
  note: "主張・q=7 移植の変更点3つ・行下限なし全タプル構成列挙の手法・検証スタック9項・再現コマンド・範囲と限界"
- path: research/experiments/four-row-q7-mu410-412-decided-20261204/output/result_q7_m10_s21.json
  role: data
  note: "μ(4,10)=21 の μレベル走査（Σ=21・20 構成・969,896 ペア・witness 2）と Σ=18..20 完全排除の結果"
- path: research/experiments/four-row-q7-mu410-412-decided-20261204/output/witnesses_mu_q7_m10_s21.jsonl
  role: data
  note: "μ(4,10)=21 witness（profile (6,3,6,6)・水平反射像込み 2 件）"
- path: research/experiments/four-row-q7-mu410-412-decided-20261204/output/witnesses_mu_q7_m11_s22.jsonl
  role: data
  note: "μ(4,11)=22 witness（profile (6,4,6,6)・2 件）"
- path: research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/search_mu7.js
  role: verifier
  note: "主探索器（calib/controlW/controlK1177_10/run モード・DUMP_SEARCHED/DUMP_WITNESS 同期書き込み）"
- path: research/experiments/four-row-q7-mu410-412-decided-20261204/scripts/verify_stage_q7.py
  role: verifier
  note: "独立 Python 実装（Fraction 外接円カタログ・独立 DFS・独自充填+completion 検査）。census/controlW/stage2/stage1 を担当"
- path: research/experiments/four-row-q7-mu410-412-decided-20261204/output/stage2_aggregate.json
  role: verifier
  note: "Stage 2: searched 全件 20,103 ペア（605 構成）の独立再探索結果（m=10: 4,398 = 4,396 eliminated + 2 witness・m=11: 5,210・m=12: 10,495 全部 eliminated）"
- path: research/experiments/four-row-q7-mu410-412-decided-20261204/output/checksums.txt
  role: data
  note: "本体出力と searched ペア CSV（本体非同梱・決定的再生成可能）の md5"
- path: research/experiments/four-row-q7-mu-level-census-20261205/README.md
  role: proof
  note: "追試(2026-12-05): μレベル全数センサス(m=7..12)の主張・手法・検証スタック6項・再現コマンド・範囲と限界。本項の「witness 数は census ではない」限界を全 μ決定済み m で閉鎖"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/census_m7_s18.jsonl
  role: data
  note: "μ(4,7)=18 の μレベル極大安全配置全 144 件（公表 witness リストと集合一致・D2 オービット 41 個）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/census_m8_s18.jsonl
  role: data
  note: "μ(4,8)=18 の μレベル極大安全配置全 6 件（すべて D2 対称・オービット 3 個×サイズ 2）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/census_m9_s20.jsonl
  role: data
  note: "μ(4,9)=20 の μレベル極大安全配置全 28 件（オービット 9 個・単一/複数欠損行が共存）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/census_m10_s21.jsonl
  role: data
  note: "μ(4,10)=21 の μレベル極大安全配置全 12 件（D2 オービット 3 個×サイズ 4）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/census_m11_s22.jsonl
  role: data
  note: "μ(4,11)=22 の μレベル極大安全配置全 16 件（D2 オービット 4 個×サイズ 4）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/census_m12_s23.jsonl
  role: data
  note: "μ(4,12)=23 の μレベル極大安全配置全 20 件（D2 オービット 5 個×サイズ 4・K1177 witness を含む）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/orbit_representatives_m789.json
  role: data
  note: "m=7..9 の D2 オービット代表 53 個（m=7: 41・m=8: 3・m=9: 9）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/scripts/search_mu7_census.js
  role: verifier
  note: "census モード追加版主探索器（全解列挙・placed マスク重複排除。fillAll/visit は solutions===null で先行実験の first-witness 意味に復元）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/scripts/census_stage2.py
  role: verifier
  note: "独立 Python 実装の拡張（fullperm: 全ペア掃引で Node センサスと解集合完全一致を判定・geom: カタログ不使用幾何検証・census: カタログ一致）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/checksums.txt
  role: data
  note: "センサス本体出力と searched ペア CSV（293ファイル・非同梱・決定的再生成可能）の md5"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/census_m10_s22.jsonl
  role: data
  note: "追試2(2026-12-05): μ+1 レベル（Σ=22）極大安全配置全 10,316 件（D2 オービット 2,599）"
- path: research/experiments/four-row-q7-mu-level-census-20261205/output/census_m11_s23_part1.jsonl
  role: data
  note: "追試2(2026-12-05): μ+1 レベル（Σ=23）極大安全配置 23,498 件の前半 11,749 行（part2 と連結で全リスト・md5 d933fb7204848250399f2bc8148e0362）"
status: computed
---

# μ(4,10)=21・μ(4,11)=22・μ(4,12)=23（4×m・q=7・行下限なし全タプル構成のプロファイル別2固定行探索）

## 主張

4×m 盤・q=7（7 点共円または 7 点共線で違反）における極大安全配置の
最小サイズは **μ(4,10) = 21・μ(4,11) = 22・μ(4,12) = 23**。これにより
**q=7 の μ(4,m) 表は m=7..15 が 18,18,20,21,22,23,24 で全確定**
（m≥13 は K1182 の μ=24）。

| m | μ(4,m) | 下界の根拠 | 上界の根拠 |
|---|--------|-----------|-----------|
| 10 | **21** | Σ=18,19,20 完全排除 + 計数定理 v(10)=18 | Σ=21 witness 2 件（幾何検証 PASS） |
| 11 | **22** | Σ=18..21 完全排除 + v(11)=18 | Σ=22 witness 2 件（K1177 の旧上界 23 を更新） |
| 12 | **23** | Σ=18..22 完全排除 + v(12)=18 | K1177 23 石 witness（幾何検証 PASS） |

1. **上界**: m=10 は profile (6,3,6,6) の 21 石 witness
   （rows {1,2,3,4,5,6},{3,8,9},{1,2,3,4,5,7},{1,2,3,4,5,6}・水平反射像
   込み 2 件）、m=11 は profile (6,4,6,6) の 22 石 witness
   （row1={3,8,9,10}・2 件）。いずれも独立幾何検証器（Fraction 厳密・
   カタログ不使用）で安全・極大を再検証 PASS。m=12 は K1177 の 23 石
   witness（本実験で幾何検証 PASS・profile (6,6,5,6)）。
2. **下界**: Σ ≤ 17 は q=7 計数下界定理（K1662・証明+機械検証済み）
   v(10)=v(11)=v(12)=18 で排除。Σ=18..20（m=10）・Σ=18..21（m=11）・
   Σ=18..22（m=12）の全行構成（arrangement）を本実験が完全排除した:
   各 arrangement で2つの最小行（同サイズは低い行番号）を固定して
   全部分集合対を走査、**合計 59,651,258 ペア（m=10: 5,418,080・
   m=11: 15,710,694・m=12: 38,522,484）で全レベル unknown=0・
   witness 0**（μレベルを除く）。よって μ 未満の極大安全配置は存在しない。

## 追試: μレベル全数センサス（2026-12-05）

先行走査の限界「witness 数は census ではない」を閉じるため、μレベル
（Σ=μ）の全 arrangement を witness 打ち切りなしで全走査した
（`four-row-q7-mu-level-census-20261205` 実験・m=7..12 全レベル）。

**μレベル極大安全配置の総数**:

| m | Σ=μ | センサス総数 | 公表 witness | D2 オービット数 | オービットサイズ |
|---|-----|------------|--------------|-----------------|------------------|
| 7 | 18 | **144** | 144(= センサスと一致) | 41 | 31×4+10×2 |
| 8 | 18 | **6** | 6(= センサスと一致) | 3 | 3×2 |
| 9 | 20 | **28** | 28(= センサスと一致) | 9 | 5×4+4×2 |
| 10 | 21 | **12** | 2 | 3 | 全 4 |
| 11 | 22 | **16** | 2 | 4 | 全 4 |
| 12 | 23 | **20** | 1 (K1177) | 5 | 全 4 |

合計 7,103,936 ペア（m=9 Σ=19 は 0 件で先行の完全排除と一致）・
全 arrangement unknown=0。**m=7..9 は公表 witness リスト（K1662 実験の
144・6・28 件）が集合として完全なセンサスであることを独立再導出で確認**
（set equality・双方向差 0）。これにより「witness ≠ census」の gap は
q=7 の μ決定済み全 m=7..12 で閉じた（m≥13 は K1182 の満容量 regime）。

**構造観察（有限観測 m=7..12・全称主張ではない）**:

1. 外側行は常に満杯 6 石。内側2行の石数和は μ−12 = m−1、各行 ≤ 6。
2. 内側行の欠損パターンは2つの regime: m=7,8 は両内側行必ず欠損、
   m=10..12 は単一欠損行 (6,6,m−7,6) 系のみ、m=9 は両方が共存。
   単一欠損行のサイズは常に m−7（存在は m ≥ 9）。
3. μ = m + 11。
4. m=10..12 は全オービットフルサイズ 4（D2 対称配置なし）。m=7..9 は
   D2 対称配置が存在（サイズ 2 オービット: m=7 は 10 個・m=8 は全 3 個・
   m=9 は 4 個）。解集合は全 m=7..12 で D2 閉。

検証: (i) 独立 Python 実装による**完全ペア空間再センサス**（全 293
arrangement・7,103,936 ペア掃引）で解集合完全一致、(ii) カタログ不使用
Fraction 幾何検証で全 226 件が安全+極大（226/226 PASS）、(iii) 決定性
4 回実行 byte-identical、(iv) 陽性対照（公表 witness との集合一致・
controlW 226 件・controlK1177_10）。

### 追試2: μ+1 レベル全数センサス m=10,11（同日）

Σ=μ+1（m=10 Σ=22・m=11 Σ=23）の全数センサスを同一コード・同一検証
スタックで実行: **N(10,22)=10,316・N(11,23)=23,498**（Python 独立
fullperm 全 1,411,200 ペア掃引で解集合完全一致・カタログ不使用幾何検証
33,814/33,814・controlW 33,814・決定性）。μレベル構造観察の境界が確定:
(1)「外側行は常に満杯」は μレベル限定で Σ=μ+1 では外側行欠損配置が直ちに
出現（m=10: 1,058・m=11: 3,484）、(2) 単一欠損行サイズは Σ−18
（μレベル m−7 → μ+1 では m−6）でプロファイル則は維持、(3) D2 対称配置が
μ+1 で再出現（m=10: 40・m=11: 11 のサイズ 2 オービット）。m=12 Σ=24 は
290 秒で未完（長期レーン候補）。

## 根拠

- **帰着**: 下界の開始 Σ=18 は出版済み計数定理の引用（再証明なし）。
  q=7 には q=6 の per-A 排除（行下限）に相当する結果が無いため、
  Σ=18..μ−1 の行構成は行下限なしの全タプル (a0,a1,a2,a3)（各 ai∈[0,6]）
  で列挙した（m=10 Σ=18: 84 構成・Σ=19: 56・Σ=20: 35・Σ=21: 20、
  m=11 は 84,56,35,20,10、m=12 は 84,56,35,20,10・計 605 構成）。
- **E 特徴づけ（既刊・証明済み L4・q 一般）**: 極大安全 ⟺ 安全 +
  全空セルが行ブロック（行がちょうど 6 石）または円ブロック（所属
  カタログ円が 6 石）。0/1 石固定行は m / m−1 個の需要を生成し、
  外側行の角セル (0,0),(0,m−1),(3,0),(3,m−1) はカタログ円に載らない
  ため空ければ需要機構が自動的に quickfail する。
- **q=7 移植の最小性**: K1672..K1676 の探索核心（2固定行・需要ベース
  分枝・quick check・completion check）は不変。変更はカタログ閾値
  （≥7 点 → 8 点局部円 C_t の m−3 個のみ・7点円不存在・各点
  incidences ≤ 2 を m=7..15 census で再導出）、円ブロック条件
  （|C∩S| = 6）、行キャップ（6）の3点のみ。
- **検証スタック**（詳細は実験 README・すべて PASS）:
  (i) カタログ較正 m=7..15 完全一致（Node + 独立 Python Fraction
  census）、(ii) Node (h,s,c,d) パラメータ型 vs Python Fraction 外接円型の
  円集合が m=10,11,12 で完全一致（7, 8, 9 円）、(iii) 陽性対照 controlW
  181 件（公表 μレベル witness 144+6+28・K1177 23石×3・本実験発見
  witness×4）を Node/Python 両実装で再発見、(iv) 掃引レベル対照
  （m=7 s18→witness・m=8 s18→witness・m=9 s19→排除・m=9 s20→witness・
  m=13 s18→排除・K1182 と整合）、(v) 幾何検証（カタログ不使用 Fraction）
  発見 witness 4件 + K1177 witness 3件 PASS、(vi) **Stage 2**: 独立
  Python が searched 全件 20,103 ペア（605 構成すべて）を再探索し
  m=10 の witness ペア (126,99) を含めて完全一致（605 構成全 PASS）、
  (vii) **Stage 1**: quickfail 分類が系統サンプル（m=10/m=11 step=7・
  m=12 step=31・合計 4,358,748 ペア）で不一致 0、(viii) 決定性: 全 14
  レベル再実行 byte-identical（ms 除く）・searched CSV 同一、
  (ix) 検証器バグの開示: 初回 DUMP_WITNESS の writeStream flush 前
  process.exit で witness ファイルが空になったバグを同期書き込みに
  修正・再実行で解決（探索本体への影響なし）。

## 範囲と限界

- 計数定理 v(m)=18 による Σ ≤ 17 排除は出版済み証明の引用であり
  本項で再証明しない。この前提が崩れれば下界の開始点が変わる。
- ~~witness 数は census ではない~~ → **追試で閉鎖（m=7..12 全域）**:
  μレベルの極大安全配置の総数は 144・6・28・12・16・20 件と全数確定した
  （2026-12-05 センサス・上記追試節）。m=7..9 の公表 witness リストは
  既に完全センサスだった（144・6・28 件・集合一致で確認）。
- Stage 1 は系統サンプル（step=7/31）。ただし Stage 2 が quickfail
  通過全ペアを独立再探索しており分類の両側をカバーする。
- witness の最小性は保証しない（上界は「このサイズの極大が実在する」
  ことのみを主張）。
- 本項で q=7 の μ(4,m) は m≥7 全域で確定。4×m μ表の残る未確定は
  q=5 の m≥12 のみ（K1641）。q=5 移植には NEED=0 の円ブロック処理
  （5点円の存在）など新規論点がある。
- センサスの構造観察（外側行満杯・内側行和 m−1・単一欠損行サイズ m−7・
  μ=m+11・regime 切り替わり・D2 対称配置の有無）は m=7..12 の有限観測であり
  一般 m への全称主張ではない。D2 より大きな同型性（平行移動・行順序を除く
  同値）は未分類。
- μ は極大サイズ最小の量で勝敗・Grundy を含まない。11×11 との接続なし。
