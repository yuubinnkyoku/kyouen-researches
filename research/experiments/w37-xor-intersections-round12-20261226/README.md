# w37-xor-intersections-round12-20261226

Round12の交差XOR・spread-complement splice・2cover trade closure全数負の統合要約。
worker詳細は `REPORT.md`、root独立結果は `root/`。

## 1. 全40,992 m4 cover・全840,151,536 pairの交差XOR走査

- universe: known27480＋r9new1670＋gen2new11524＋r11new236＋r10only82
  =40,992 distinct（全件200直線loads4）。C/OpenMP16threadsで1.46秒。
- 最大交差 **176**、s>176 pair **0**。s176=互いに24本置換のa24 trade、
  どのpairからもa<24 tradeは出ない。
- s=150 pairs **84,692**。400点の交差loadを全件厳密計算し**constant load3は0**、
  190種の署名は全て非constant。c=3なら `H=A△B` が100直線loads2の新2coverだが、
  成立0。A∩B/A∖B/B∖Aからも2coverなし。
- pure Python audit23/23一致、known1428 profile self-test一致。
- `output/results.json`, `candidate_results.json`, `scan_audit.json`, `scan_pairs.c`,
  `verify_candidates.py`, `audit_scan.py`。

## 2. Spread-complement splice全数負（root）

DeepSeek round12提案: trivial-stabilizer m4 cover MとM^cにそれぞれspread S,Tが
含まれれば `H=S∪T` は100直線loads2の新2cover、`N=(M∖S)∪T` はm4でM∩Nは150直線
load3。tracked全spread1,176本（`w37-spread-pack-round6.../exactcover_all.json`）と
明示新m4 cover全13,512個を照合。**全件でM内含有spread0、M^c内含有spread0**、
both候補0。内訳gen2new11524・r9new1670・r11new236 (`root/spread_splice_scan.json`)
＋r10only82 (`root/spread_splice_r10only82.json`)。spread splice経路から新2cover0。

## 3. 既知2cover1428のtrade-switch closure（root）

抽出2955trade（size24..50）を既知pseudo-invariant2cover1428へ反復適用。
wave1で族外target2（ともにY0_type、ovY0 21/24）、wave2で新0、**1430で飽和**。
2 targetはSp walkが固定1428 maskへ103,007/35,062 stepで命中する既知orbit移送。
新2cover/新orbit0。`root/m2_trade_closure.json`, `.log`。

## 限界

有限明示catalog・固定trade集合・既知spread集合に対する全数結果。一般の
2cover非存在や多親Boolean演算・新trade集合でのclosureは未探査。新しい2cover・
非対称2cover・固定Y0解決は未達。
