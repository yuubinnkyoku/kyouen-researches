---
id: K3252
title: "六行・q=7の満容量安定化上界は259 — mod9五行補題の六行盤拡張でblocker円は外部3行に限られ、同弦energy・Melchior反転の五行手法が六行に移植できる。Melchior per-stone予算でq=6列の一般上界も系統鋭鋭化、M_{5,6} ∈ [23, 245]"
kind: proposition
status: proved
topics: [rectangles, geometry, variants, grundy]
aliases: []
relations:
- type: extends
  target: K0332
  note: "五行・q=7の同弦energy+Melchior反転の上界158の手法を六行・q=7へ移植。blocker円の2+2+2/2+2+1分類はMOD9-SIXで六行でも成立"
- type: extends
  target: K0072
  note: "mod9五行補題の六行盤拡張(MOD9-SIX)。6行から5行選ぶ6通りの行集合はすべて隣接対を含みC∈Zが従い、非連続4集合{0,1,2,3,5},{0,1,2,4,5},{0,1,3,4,5},{0,2,3,4,5}でもmod9矛盾(全81組×全ケース可能組0)"
- type: extends
  target: K1789
  note: "per-stone充填置換にMelchior反転のk点直線族上界floor((C(N,2)-3)/(C(k,2)+k-3))を追加(MEL-PS)。q=6ではMelchiorがD(N,4,2)を下回りU_{w,6}が系統改善。q=7ではper-stone予算は(1以上の範囲で)U_{w,7}に一切影響しないことが全称証明で閉じた(QGE7-NOOP)"
- type: depends_on
  target: K0342
  note: "六石行の同弦energy上界29(等差数列で達成・鋭い)。六行盤の外部行対予算C(5,2)·29=290の根拠"
- type: depends_on
  target: K0318
  note: "固定幅一般上界U_{w,q}の枠組み・整数最適化。出版値6点(40,29,140,77,3870,2022)とK1789アンカー138を回帰アンカーとして完全再現"
- type: supports
  target: K0806
  note: "M_{6,7}の上界を402から259へ鋭鋭化。M_{6,7} ∈ [23, 259](下界23は6x22 witnessのまま)"
- type: supports
  target: K0723
  note: "M_{5,6}の上界を249から245へ鋭鋭化。M_{5,6} ∈ [23, 245]"
artifacts:
- path: research/experiments/six-row-q7-sharpening-0930z-20261225/README.md
  role: proof
  note: "MOD9-SIX補題の証明・blocker分類・弦対予算290・Melchior反転36・整数最適化253・MEL-PS・q=6列新旧表・QGE7-NOOP・検証と限界"
- path: research/experiments/six-row-q7-sharpening-0930z-20261225/scripts/upper_bound_verify.py
  role: verifier
  note: "mod9全ケース剰余検査・K0342回帰(12,376六点集合+427,350行対)・per-stone四種全表・整数計画(6,7)/(5,7)/(5,6)・K0318/K1789回帰アンカー・全列挙交差検算"
- path: research/experiments/six-row-q7-sharpening-0930z-20261225/scripts/circle_audit.py
  role: verifier
  note: "6x6..6x12・5x6..5x12の全三点組円完全生成(計139,252円)。6点以上の円で5行以上占有は0件"
- path: research/experiments/six-row-q7-sharpening-0930z-20261225/output/upper_bound_verify.json
  role: data
  note: "全検査結果(ALL PASS・決定的)"
- path: research/experiments/six-row-q7-sharpening-0930z-20261225/output/circle_audit.json
  role: data
  note: "8盤の円センサス・違反0・(点数,占有行)ヒストグラム"
scope: "標準整数格子の固定幅w×m盤・q点版。(6,7)とq=6列の十分上界の鋭鋭化とmod9補題の六行拡張。真の安定化長の値ではない。q≥8のU不変判定はw=3..12の数値判定+緩和上界"
evidence: "手証明(MOD9-SIX・U67・MEL-PS・QGE7-NOOP q=7全称)+機械較正(mod9全81組×全行集合・139,252円の完全生成・K0342回帰・K0318出版値6点+K1789アンカー完全再現・整数計画の全列挙独立検算・決定的再実行)"
---

# 六行・q=7の満容量安定化上界は259 — mod9補題の六行拡張とMelchior per-stone予算

## 命題パッケージ

**MOD9-SIX（補題・新規）** 標準六行盤（y ∈ {0..5}）で 6 点以上の盤内格子点を
持ち 5 行以上を占有する円は存在しない。6 点 > 5 行でどこかの行に 2 点があり
−B ∈ Z。6 通りの 5 行集合はすべて隣接行対を含むため C ∈ Z・D ∈ Z・
N = B²+C²−4D ∈ Z が従い、各占有行で N−(2y+C)² が平方数を要するが、
mod 9 の平方剰余 {0,1,4,7} と全 81 組 (C mod 9, N mod 9) の組み合わせで
どの行集合でも矛盾する（連続 2 集合は K0072 と同一、非連続 4 集合が新規）。

**U67（主定理）** 6×m・q=7 について

\[
M_{6,7} \le 259 \qquad(\text{旧 } 402)。
\]

blocker 円（p + ちょうど 6 石 = 7 点）は MOD9-SIX で高々 4 行を占有し、
p の行を除いて外部は高々 3 行。各行高々 2 点から種類 0 円は外部 3 行の
2+2+2（3 弦対）、種類 1 円は 2+2+1（1 弦対）。外部 5 行の行対
C(5,2)=10 組・各行の同弦 energy ≤ 29（K0342）から 3x+y ≤ 290。
Melchior 反転（外部石 ≤ 30、5 点以上直線族 floor((C(30,2)−3)/12) = 36）から
y ≤ 36b ≤ 180。よって 2x+y ≤ 253（x=37, y=179 で達成）で、
利用不能点は b+2x+y ≤ 258。全 m ≥ 259 で全極大は 36 石・
g(S) = (36−|S|) mod 2。下界 23（6x22 witness）と合わせ

\[
\boxed{M_{6,7} \in [23,\ 259]} \qquad(\text{旧 } [23, 402])。
\]

**MEL-PS（新手法）** 対象行の石 s を通る種類 1 円の個数は
Melchior 反転の k = r−1 点直線族上界

\[
\left\lfloor\frac{\binom N2 - 3}{\binom{r-1}2 + r - 4}\right\rfloor
\]

以下。K1789 の充填数 D(N,r−1,2) と組み合わせ、K0318 の各石予算は
min(naive, D, Melchior) に置換できる。r=5（q=6）では Melchior が最鋭
（N=20 で 26 < D(20,4,2)=30 < naive 31）。

**Q6-COL（系）** q=6 列の一般上界が系統的に改善される:
w=4: 103→101、w=5: 249→245、w=6: 495→488、w=7: 862→853、
w=8: 1379→1367、w=9: 2069→2053、w=10: 2957→2937、w=11: 4068→4044、
w=12: 5427→5398（w=3 は P/e 予算支配で不変）。特に

\[
\boxed{M_{5,6} \in [23,\ 245]} \qquad(\text{旧 } [23, 249])。
\]

**QGE7-NOOP（否定定理）** r=6（q=7）では d0 = 20, d1 = 10 = d0/2 で
d0x+d1y = 10(2x+y) ≡ 0 (mod 10) より H = floor(Q/10) であり、
達成に必要な y は高々 1 個。per-stone 予算が 1 以上を保つ限り
**U_{w,7} は各石予算の鋭鋭化では一切動かない**（全称）。
r ≥ 7 でも緩和上界 H ≤ 2Q/d0 は per-stone 非依存で、
端数に入る y は高々 1 個 ((d0−1)/d1 < 2)、w=3..12 の数値判定でも
q=8,9 の U は不変。K1789 が「q≥6 では数値的改善は主張しない」と
残した点の完全な事後判定: **q=6 では MEL-PS で改善、q≥7 では種類 1 側の
精密化では改善なし**。(5,7)/(6,7) の上界改善には弦対ルート
（K0332 型）が必要であることの構造的説明でもある。

## 証明の所在

MOD9-SIX・U67・MEL-PS・QGE7-NOOP の証明と数値表は実験 README に置く。
機械検証は mod9 剰余全ケース・8 盤の円完全生成（139,252 円・違反 0）・
K0342 回帰・K0318 出版値 6 点 + K1789 アンカー 138 の完全再現・
整数計画の全列挙独立検算・決定的再実行（byte-identical 2 回）。

## 限界

- U67・Q6-COL は十分条件（上界）であり真の安定化長ではない。
  M_{6,7} ∈ [23, 259]、M_{5,6} ∈ [23, 245] が本項目の帰結。
- 円監査は m ≤ 12 の有限範囲。MOD9-SIX の全称根拠は手証明。
- blocker 円の実盤面での弦対消費・t_5 族の実現監査（K0332 の
  verify_packing.py 相当）は本項目では実施していない。上界の
  正当性には不要。
- q≥8 の「U 不変」は w=3..12 の数値判定と緩和上界による。
  q=7 の U 不変は全称。
- 6x23 SAT 前線は別レーンが takeover 中。本項目は上界のみを扱う。
