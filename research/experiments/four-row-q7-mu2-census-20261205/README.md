# four-row-q7-mu2-census-20261205 — q=7 4×10 μ+2 レベル (Σ=23) 全数センサス N(10,23)=356,116

実験日: 2026-12-05 (高速レーン・q=7)
関連 K 項目: K1702 (本実験の成果)、K1701 (オールフル計数・位相転移)、K1677/K1662 (μ値・μレベルセンサス)

## 主張

4×m 標準整数格子・q=7・m=10 において、μ+2 レベル (Σ=μ(4,10)+2=23) の
**極大安全配置の総数は N(10,23)=356,116**（unknown 0・全数性は E特徴づけ L4 により保証）。

- 走査: 行下限なし全タプル構成 4 個 (単一欠損行 5+6+6+6 系)・
  211,680 ペア・quickfail 185,656・searched 26,024・**unknown 0**・7.3 秒。
- プロファイル別: (5,6,6,6)=33,580・(6,5,6,6)=144,478・(6,6,5,6)=144,478・(6,6,6,5)=33,580。
- 併せて μ+1 セルを再検証: **N(10,22)=10,316**・**N(11,23)=23,498**
  (いずれも unknown 0・K1677 追試の公表値と一致・本実験の独立再走査)。

## 検証スタック

1. **fullperm**: 独立 Python 実装 (census_stage2_q7.py・公表実験と byte-identical,
   blob sha 7708d70f) による全ペア掃引が 4 構成全てで Node センサスと
   解集合完全一致 (set equality・双方向差 0)。
2. **fastgeom**: 新規の全解幾何検証器 (verify_fast_geom_q7.py・≥7 点円カタログのみで
   安全性+極大性を検証する根拠はスクリプトヘッダ) が 356,116/356,116 PASS。
3. **geom**: 公表エンジン geom モード (≥3 点円・さらに独立) が head-2,000 標本で
   2,000/2,000 PASS。
4. **決定性**: センサス再実行が全解リスト byte-identical
   (md5 4d9336f2cfb588d77037ac46858a0c2e・47,027,917 bytes・356,116 行)。
5. エンジン search_mu7_census.js は公表 μレベルセンサス実験のものと
   byte-identical (blob sha d5d53e11)。

## 構造観察 (有限観測・全称主張ではない)

- **欠損行は内側優勢**: 内側行 (rows 1,2) 欠損 288,956 件 vs 外側行 (rows 0,3)
  欠損 67,160 件 (比 4.30)。**q=6 m=10 μ+2 は外側優勢 (1.28倍・K1700) と逆の
  現象**。行ごとの内訳: row0=33,580・row1=144,478・row2=144,478・row3=33,580。
- **D2 オービット**: 89,029 オービット、全てサイズ 4 (列鏡映・行鏡映で不変な
  対称解は 0 件)。q=6 (サイズ 2 オービット多数・K1700) との対比点。
- **欠損列集合**: 各行は 4 列を欠く。最多欠損集合は {0,1,8,9} (33,528 回) で
  端寄せ、次いで {0,1,2,9}/{0,7,8,9} (鏡映対・各 30,458)。452 種の欠損集合が出現。

## 出力

- `census_result_m10_s23.json`: 走査統計 (構成別 pairs/quickfail/searched/solutions)。
- `census_m10_s23.md5`: 全解リスト (47.0MB・356,116 行) の md5。
  **リスト本体はサイズのため出版していない** (K1699 先例に倣う)。
  再生成: `DUMP_WITNESS=out.jsonl node scripts/search_mu7_census.js census 10 23`
  → md5 一致 (決定性記録 census_result_m10_s23_rerun.json 同梱)。
- `sample_m10_s23_head2k.jsonl`: 先頭 2,000 解の標本。
- `analysis_m10_s23.json`: 構造解析 (欠損行・D2・欠損集合ヒストグラム)。
- `census_result_m10_s22.json` / `census_result_m11_s23.json`: μ+1 再検証の走査統計。

## 再現コマンド

```sh
DUMP_WITNESS=out.jsonl node scripts/search_mu7_census.js census 10 23
node scripts/search_mu7_census.js census 10 22   # μ+1 m=10
node scripts/search_mu7_census.js census 11 23   # μ+1 m=11
python3 scripts/census_stage2_q7.py fullperm 10 23   # 独立全ペア (構成ごと)
python3 scripts/verify_fast_geom_q7.py 10 out.jsonl  # 全解幾何検証
python3 scripts/analyze_m10_s23.py <out.jsonl>       # 構造解析
```

## 範囲と限界

- 完全性は公表 L4 (E特徴づけ) と公表円カタログ (m=10: ≥7 点円は 7 個の 8 点局部円)
  に依拠。両者の訂正は本結果に波及する。
- μ+2 の m=11 (Σ=24) はオールフルセルで K1701 の IE 計数 N(11,24)=29,504,907,548
  (二重実装) が担う。μ+2 m≥12 (Σ≥25) は 4(q−1)=24 超で解なし (自明)。
  すなわち **q=7 μ+2 列の未計算セルは m=7,8,9 のみ** (m≥10 は全て確定)。
- 構造観察は有限観測。11×11 空盤・19 roots・二石 root {60,27}・第三手 {100,108}・
  S2・全 closure class は全時点 UNKNOWN・本結果は verdict を消費しない。
