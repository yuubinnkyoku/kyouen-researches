---
id: K2205
title: "放物線盤の RSA ジャミング分布 — 平均サイズは n=8..40 で 7.7→18.5 と約 n^0.55 で増加し、標準偏差も 1.0→4.8 へ広がる（正方盤 K2179 の sd≈1 の集中とは対照的）。最小側 s(n)（K2191）とは乖離し、最大側 K=n+2（K2190）にも遠い"
kind: proposition
status: observed
topics: [geometry, maximal-safe, statistics]
aliases:
- RSA jamming on the parabola board grows like n^0.55
- typical maximal zero-sum-free sets are much larger than minimum maximal ones
relations:
- type: related
  target: K2179
  note: "K2179 は正方盤の RSA 平均が約 1.43n に sd≈1 で集中することを示した。本項は放物線盤では平均が n の冪（約 n^0.55）で伸び、ばらつきも広がることを対照として与える。過程は同じランダム逐次吸着である"
- type: related
  target: K2189
  note: "放物線盤の零和対応と s/K の計算値。本項の平均は s(n)（n=30 で9）と K(n)=n+2（同32）の間にあり、典型サイズの過程依存性を示す"
- type: related
  target: K2191
  note: "最小極大側の漸近（s(n) は n=30 でも9）。RSA の典型サイズ（n=30 で平均15.8）は最小側の約1.75倍であり、貪欲な無作為配置が極小極大配置に到達しにくいことは正方盤（K2179）と同じ傾向である"
artifacts:
- path: research/experiments/parabola-zerosum-20261212/rsa_parabola.py
  role: solver
  note: "放物線 RSA の実装。三つ組和の集合でブロックを管理し、直接判定で標本の極大性を検証する。固定シード 20261212"
- path: research/experiments/parabola-zerosum-20261212/output/rsa.json
  role: data
  note: "n=8..40 のジャミングサイズ分布（平均・sd・分位点）。sha256 は experiment README に記載"
- path: research/experiments/rsa-observed-k2205-k2206-thirdparty-xcheck-1650z-20261212/README.md
  role: verification
  note: "第三者検証キット（1400zレーン・出版セッションと独立）。X1入力pin 5/5 byte-exact・X2再実行が出版outputとsha256一致・X3 test_geom 2 tests PASS・XCHECK_RSA OK=5 BAD=0"
- path: research/experiments/rsa-observed-k2205-k2206-crossratio-xcheck-1700z-20261212/README.md
  role: verification
  note: "第二第三者検証キット（1650zレーン・1400zレーンとも独立）。Q(√3)交叉比幾何（第5実装）でsum==0⇔共円をn=8..20全列挙・RSA全13,000試行がfrom-scratch独立過程と要素完全一致・全軸PASS"
scope: "標本に基づく観測（status: observed）。n=8,12 は各3000試行、16,20 は2000、30,40 は1500試行。平均の標準誤差は約 sd/√N ≈ 0.02〜0.12。指数約0.55 は両対数回帰の目安であり、漸近形 J ~ c·n^α の主張ではない（α の値は有限範囲のフィット）。各盤2試行について直接判定による極大性を検証済み。"
evidence: "平均 J：n=8→7.70 (sd 0.96)、12→9.56 (1.54)、16→11.14 (2.03)、20→12.76 (2.66)、30→15.76 (3.69)、40→18.54 (4.80)。J/√n は 2.72, 2.76, 2.79, 2.85, 2.88, 2.93 と緩やかに上昇し、両対数傾きは約0.55。最小観測値は s(n) と同水準（n=40 で12、s(40) は未確定だが9以上）まで下がり、最大観測値は K=n+2 に漸近する（n=40 で41、K=42）。正方盤（K2179、sd≈1 一定）とは異なり、ばらつきが平均とともに広がる。"
---

# 放物線盤の RSA ジャミング

## 1. 過程

放物線盤 `[−n, n]` の零和ゲーム（K2189）に対して、まだ安全な空点から
一様に選び続けて極大零和自由集合を作る過程（RSA）の終端サイズ J を測る。
点 t は、配置済みの三つ組の和が −t になるときブロックされる。

## 2. 結果

| n | 試行 | 平均 J | sd | 最小 | 中央 | 最大 | K=n+2 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 3000 | 7.70 | 0.96 | 6 | 7 | 10 | 10 |
| 12 | 3000 | 9.56 | 1.54 | 7 | 9 | 14 | 14 |
| 16 | 2000 | 11.14 | 2.03 | 8 | 11 | 18 | 18 |
| 20 | 2000 | 12.76 | 2.66 | 9 | 12 | 22 | 22 |
| 30 | 1500 | 15.76 | 3.69 | 11 | 15 | 32 | 32 |
| 40 | 1500 | 18.54 | 4.80 | 12 | 17 | 41 | 42 |

要点：

- 平均は n=8 の 7.7 から n=40 の 18.5 まで増加し、両対数傾きは約 0.55。
  J/√n は 2.72→2.93 と緩やかに上昇しており、純粋な √n 則を超える傾向にある。
- **ばらつきが広がる**：sd は 0.96→4.80 と増加する。
  正方盤の RSA（K2179）では sd≈1 に留まり分布が狭かったのと対照的である。
  放物線盤では終端サイズの多様性が過程のスケールとともに育つ。
- 最小観測値は最小極大サイズ s(n) の近傍（n=20 で9、s(20)=8）まで下がり、
  最大観測値は K=n+2 に漸近する（n=40 で41）。分布は極値の間を広く覆う。

## 3. 解釈と限界

- 典型的な極大零和自由集合のサイズは、最小側 s(n)（n=30 で9）より十分大きく、
  最大側 n+2（同32）より十分小さい。平均はその幾何平均的な位置（約 √(s·K) ≈ 17）にも近い。
- 指数 0.55 は有限範囲（n≤40）のフィットであり、漸近形の主張ではない。
  より大きい n での減衰・飽和は未検証である。
- s(n) の漸近形（K2191/K2200）との関係——RSA 平均が s(n) の何倍で伸びるか——は、
  s(n) の理論的理解と合わせて今後の課題である。

## 4. 第三者検証（2026-12-12 1650z xcheck）

1400z長期レーン（出版セッションと独立）による第三者検証キット
`research/experiments/rsa-observed-k2205-k2206-thirdparty-xcheck-1650z-20261212/`（K2206と合同）:

- **X1**: 入力5ファイル（本キット geom.py・rsa_parabola.py・test_geom.py + K2206側2ファイル）が
  出版版と git blob SHA1 で byte-exact（5/5）。
- **X2**: `rsa_parabola.py` 再実行（固定シード20261212）で `output/rsa.json` が
  出版 pin sha256 `a6e2c66d…` と byte-exact 一致。6盤面の統計値も全て一致。
- **X3**: `test_geom.py` PASS（零和述語と独立円行列式述語が n=3..6 の全四点組で一致、
  手計算4例含む）。
- 判定: **XCHECK_RSA OK=5 BAD=0**。

status は observed のまま（本検証は決定性・byte-exact再現性・基盤述語の独立確認であり、
定理化ではない）。

### 4b. 第二第三者検証（2026-12-12 1700z xcheck・交叉比・軌跡検証）

1650z長期レーン（1400zレーン・出版セッションとも独立）による第二キット
`research/experiments/rsa-observed-k2205-k2206-crossratio-xcheck-1700z-20261212/`:

- **幾何（第5実装）**: Q(√3) 正確交叉比（4点が一般円上 ⇔ CR が実数 ⇔
  Im(P·conj(Q))=0）による共円判定。sum==0 ⇔ 共円 が n=8,12,16,20 は
  **全列挙**（104/362/870/1714 quads）、n=30,40 は各20000サンプルで 0 mismatch。
- **軌跡検証**: RSA 過程そのもの（増分 blocked 集合ロジック）を、各ステップ
  全三重組を再列挙する from-scratch 独立過程と、同一 rng チェーンで
  **試行単位の要素比較**。全6盤 13,000 試行が要素完全一致
  （first_divergence=None）。published 要約統計（float 含む）も全盤完全再現。
- **決定性**: 再実行（seed 20261212）が出版 `rsa.json` と sha256 byte-exact。
- 判定: **全軸 PASS・0 fails**。所見: J/√n の n=16 は正確な平均 11.137 からは
  2.78（本文表記 2.79 は表示値からの丸め、cosmetic）。
- status は observed のまま。
