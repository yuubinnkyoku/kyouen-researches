---
id: K2206
title: "Eisenstein 菱形盤の RSA ジャミング — 平均は約 1.55n に sd<1 で集中し正方盤型（K2179 と同型の集中）。最大観測から K₇≥13・K₈≥16 の下界が得られる。放物線盤 K2205 の拡散型とは対照的"
kind: proposition
status: observed
topics: [geometry, maximal-safe, statistics]
aliases:
- RSA jamming on the Eisenstein rhombus board concentrates near 1.55n
- triangular lattice RSA gives lower bounds K7>=13 and K8>=16
relations:
- type: related
  target: K2179
  note: "正方盤の RSA は平均約1.43n・sd約1に集中した。本項の Eisenstein 菱形盤は平均約1.55n・sd<1と同型の集中を示し、格子形状を変えても RSA の集中現象は保たれる"
- type: related
  target: K2205
  note: "放物線盤の RSA は平均が約 n^0.55 で伸び sd も広がった（拡散型）。本項はその対照であり、「集中するか拡散するか」が盤の幾何（格子か代数曲線か）で分かれることを示す"
- type: related
  target: K2181
  note: "Eisenstein 菱形盤の K_n・s_n（n≤6 で確定）と禁止四点数を与えた正本。本項の平均は s_n と K_n の間にあり、最大観測値は n=7,8 の K の下界を与える"
artifacts:
- path: research/experiments/eisenstein-rsa-20261212/rsa_eis.py
  role: solver
  note: "菱形盤 RSA の実装。禁止判定は ../eisenstein-lattice-20261212/geom.py を共有し、ブロック判定は禁止四点リストによる。固定シード 20261212"
- path: research/experiments/eisenstein-rsa-20261212/output/rsa.json
  role: data
  note: "n=4..10 のジャミングサイズ分布。sha256 は experiment README に記載"
- path: research/experiments/eisenstein-rsa-20261212/output/ils_record.json
  role: data
  note: "n=9,10 の ILS（反復局所探索）による下界探し（各420秒・75万/53万反復、RSA最大16/18を更新できず）。証人は両判定で検証済み"
- path: research/experiments/rsa-observed-k2205-k2206-thirdparty-xcheck-1650z-20261212/README.md
  role: verification
  note: "第三者検証キット（1400zレーン・出版セッションと独立）。X1入力pin 5/5 byte-exact・X2再実行が出版outputとsha256一致・X3独立禁止四点カウンタ5/5一致・XCHECK_RSA OK=5 BAD=0"
- path: research/experiments/rsa-observed-k2205-k2206-crossratio-xcheck-1700z-20261212/README.md
  role: verification
  note: "第二第三者検証キット（1650zレーン・1400zレーンとも独立）。Q(√3)交叉比幾何（第5実装）で禁止quad集合がn=4..8で完全一致・RSA全10,700試行がfrom-scratch独立過程と要素完全一致・全軸PASS"
scope: "標本に基づく観測（status: observed）。菱形パッチ n=4..10、試行数 800〜3000。n=9,10 の最大観測値（16, 18）は RSA 実行で得られた安全集合の大きさであり、K₉・K₁₀ の下界としてのみ主張する（K₇=14・K₈=16 は後に分枝限定で完全証明された。K2181 追補参照）。平均の標準誤差は約0.02程度。"
evidence: "平均 J：n=4→6.60 (sd 0.52, K=7, s=5)、n=5→8.05 (0.66, K=10, s=5)、n=6→9.38 (0.76, K=12, s=6)、n=7→10.72 (0.81)、n=8→12.38 (0.91)。平均/n は 1.65, 1.61, 1.56, 1.53, 1.55 と横ばい。最小観測値は s_n と一致する盤がある（n=4 で5=s₄、n=6 で7>s₆=6）。最大観測値は n=4,5,6 で K_n に漸近し（7,10,12）、n=7 で13、n=8 で16に達したため K₇≥13、K₈≥16 の下界が得られた（追補: Go 分枝限定により K₇=14 と K₈=16 がいずれも完全証明された—K₈ は伝播bound付き v2 で 466,956,216 ノード完走。RSA 最大観測16は真値に一致した）。各盤2試行について禁止四点リストによる安全・極大を直接検証済み。"
---

# Eisenstein 菱形盤の RSA ジャミング

## 1. 過程と結果

K2181 の菱形パッチ `[0,n)²`（三角格子）にランダム逐次吸着を適用した。
終端サイズ J の分布：

| n | 点数 | 禁止四点 | 平均 J | sd | 最小 | 中央 | 最大 | 既知 K / s |
|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 4 | 16 | 142 | 6.60 | 0.52 | 5 | 7 | 7 | 7 / 5 |
| 5 | 25 | 642 | 8.05 | 0.66 | 6 | 8 | 10 | 10 / 5 |
| 6 | 36 | 2250 | 9.38 | 0.76 | 7 | 9 | 12 | 12 / 6 |
| 7 | 49 | 6317 | 10.72 | 0.81 | 7 | 11 | 13 | ≥13 / ? |
| 8 | 64 | 14066 | 12.38 | 0.91 | 9 | 12 | 16 | 16 / 8 |
| 9 | 81 | 28562 | 13.74 | 0.92 | 10 | 14 | 16 | ≥16 / ? |
| 10 | 100 | 52160 | 15.31 | 0.99 | 13 | 15 | 18 | ≥18 / ? |

## 2. 解釈

- 平均/n は 1.65→1.55 と緩やかに低下して横ばいであり、sd は全盤で1未満に留まる。
  これは正方盤（K2179：平均約1.43n・sd≈1）と同型の**集中現象**であり、
  三角格子に変えても保たれる。
- 放物線盤（K2205）では平均が約 n^0.55 で伸び sd も広がった。
  「集中型（格子盤）」と「拡散型（代数曲線盤）」の対照が3盤で揃った形になる。
- 最大観測値から K₇≥13、K₈≥16 の下界が得られた（後に K₇=14・K₈=16 とも
  分枝限定で完全証明された。K2181 追補参照）。
  n=9,10 では最大観測16・18が下界を与え、ILS による75万反復の探索でも
  更新できなかったため、K₉・K₁₀ の真値はこれらに近い可能性があるが未証明である。
- 最小観測値は s_n に近い（n=4 で s₄=5 に一致）が、平均は s_n より十分大きい。

## 3. 第三者検証（2026-12-12 1650z xcheck）

1400z長期レーン（出版セッションと独立）による第三者検証キット
`research/experiments/rsa-observed-k2205-k2206-thirdparty-xcheck-1650z-20261212/`（K2205と合同）:

- **X1**: 入力5ファイル（rsa_eis.py・eisenstein-lattice/geom.py + K2205側3ファイル）が
  出版版と git blob SHA1 で byte-exact（5/5）。
- **X2**: `rsa_eis.py` 再実行（固定シード20261212）で `output/rsa.json` が
  出版 pin sha256 `1c9c89ae…` と byte-exact 一致。5盤面の統計値も全て一致。
- **X3**: 独立実装（全整数Bareiss 4×4行列式・geom.py 非依存）による禁止四点数の再計算が
  n=4..8 で 142/642/2250/6317/14066 と完全一致（内訳 共線 10/64/234/660/1524・
  真円 132/578/2016/5657/12542）。
- 判定: **XCHECK_RSA OK=5 BAD=0**。

status は observed のまま（本検証は決定性・byte-exact再現性・基盤述語の独立確認であり、
定理化ではない）。

### 3b. 第二第三者検証（2026-12-12 1700z xcheck・交叉比・軌跡検証）

1650z長期レーン（1400zレーン・出版セッションとも独立）による第二キット
`research/experiments/rsa-observed-k2205-k2206-crossratio-xcheck-1700z-20261212/`:

- **幾何（第5実装）**: Q(√3) 正確交叉比による共円・共線判定で、禁止 quad
  **集合**が published primary（整数行列式）と n=4..8 で完全一致
  （142/642/2250/6317/14066）。n≤6 は kit independent（外心法）とも完全一致。
- **軌跡検証**: 独立 quad リストによる from-scratch 過程（ビットマスク非依存）
  と同一 rng チェーンで全5盤 10,700 試行が**要素完全一致**
  （first_divergence=None）。published 要約統計も全盤完全再現。
  初回10試行/盤は独立述語で安全性・極大性も直接検証（published は2試行/盤）。
- **決定性**: 再実行（seed 20261212）が出版 `rsa.json` と sha256 byte-exact。
- 判定: **全軸 PASS・0 fails**。status は observed のまま。
