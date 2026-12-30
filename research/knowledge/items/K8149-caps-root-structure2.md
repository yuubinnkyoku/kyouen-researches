---
id: K8149
title: P の内部区間根数律の構造化 — Lemma R (根の t* 側制限・全称定理: 偶 j の根は t > t* 側、奇 j は t < t* 側のみ、誤り偶奇側の区間は根なし) + Lemma V (V'' 反転構造・jk=6..38 機械証明帯: 反転区間で V'' ちょうど 1 根・他 0 根、正しい偶奇側で V'' > 0・誤り側で V'' < 0) + 帯内で「非反転区間の根数はちょうど 0 か 2」の構造的証明 (凸性)
kind: proposition
status: verified
topics: [fixed-width, caps-counting, root-structure]
aliases: [root-side-lemma, inflection-lemma]
relations:
- type: builds-on
  target: K8146
  note: 積形式 P = A·O_n + G を H = P/O_n = A + V (V = G/O_n) と分解するのが出発点。A が一次なので H'' = V'' となり、区間ごとの凸性解析が可能になる
- type: builds-on
  target: K8148
  note: 骨格符号定理・偶奇骨格系・センサスの上に構築。Lemma R は K8148 の系1 を強化 (偶数個 → 誤り側はちょうど 0 個)。Lemma V により帯内ではセンサスの根数 {0,1,2} が列挙でなく構造的に証明される
- type: related
  target: K8145
  note: 「Sturm 根構造の全 jk 定理」の第二段。閾値根 (jk, ∞) の一意性は K8148 センサスで全 jk 帯確認済み、本項目は内部区間の根数律を構造化
artifacts:
- path: research/experiments/caps-root-structure2-20261230/README.md
  role: proof
  note: Lemma R の証明 (A < 0・sign V = (−1)^j·sign f・f の単調性) と Lemma V の系 (凸性による根数 ≤ 2・凹性による 0 根)
- path: research/experiments/caps-root-structure2-20261230/scripts/lemma_rv.py
  role: verifier
  note: V'' = N/O³ の monic 計算・区間別 Sturm 根数 (QQ 厳密)・主張検証 (flip 1 根・非 flip 0 根・correct/wrong 符号則)・帯の逐次マージ
- path: research/experiments/caps-root-structure2-20261230/output/lemmaV_band.json
  role: evidence
  note: 259 区間レコード (jk=6..38・correct 124 / wrong 107 / flip 28・違反 0)
- path: research/experiments/caps-root-structure2-20261230/MANIFEST.sha256
  role: manifest
scope: "w=3。定理として主張: Lemma R (全称・両族・jk ≥ 6: 内部区間の根は正しい t* 側のみ、誤り偶奇側の区間は根なし)。機械証明帯として主張: Lemma V (jk=6..38: 反転区間 I_⌊k*⌋ で V'' ちょうど 1 根、他の内部区間で 0 根、正しい偶奇側で V'' > 0・誤り側で V'' < 0) とその系 (帯内の非反転区間の根数は 0 か 2 が構造的に確定)。予想として主張: Lemma V の全称化 (jk ≥ 39 は未検証、jk=39,40 は計算枠超過)。主張しないこと: 反転区間根数 = 1 の全称証明・0-vs-2 (侵食則) の決定・新規閾値・cross(jk) オフセット帯・w ≥ 4・d=1/d=0・11×11・ゲーム勝敗。"
evidence: "lemma_rv.py 6 段チャンク実行 (各 ≤ 295 秒・QQ 厳密 Sturm): 259 区間中 flip 28 すべて V'' 1 根、非 flip 231 すべて 0 根、correct 124 すべて V'' > 0、wrong 107 すべて V'' < 0 (違反 0)。系: correct 区間で H 凸 → 根数 ≤ 2 (帯内)、wrong 区間は Lemma R で全称的に根なし。K8148 センサス (jk ≤ 40) と jk ≤ 38 帯で完全整合。検証器: caps-root-structure2-20261230"
---

# K8149: Lemma R (根の側制限) と Lemma V (反転構造)

## Lemma R (全称・証明つき)

H = P/O_n = A + V とおく (A = 2^half·B 一次、V = G/O_n)。
jk ≥ 6 では B(3/2) < 0 (num: 3.5−2jk, cross: 6.5−2jk) かつ B 減少より
A < 0 on [3/2, ∞)。H = 0 ⟺ V = −A > 0。骨格領域で sign FF = (−1)^fl、
I_j 上 sign O_n = (−1)^{fl−j} より **sign V = (−1)^j·sign f(t)**。
f(t) = t²+t−2n−2 は単調増加で骨格内唯一根 t* を持つので:

- 偶 j 区間の根はすべて t > t* 側、奇 j 区間の根はすべて t < t* 側。
- t* より上の奇 j 区間・下の偶 j 区間は根を 1 つも持たない (全称・両族)。

K8148 系1 (唯一の奇数区間 = 反転区間) の強化であり、別証。

## Lemma V (jk=6..38 機械証明帯)

V'' の分子 (次数 3fl) を各区間で Sturm (QQ 厳密):

| 主張 | 検証 |
|---|---|
| 反転区間 I_⌊k*⌋ で V'' はちょうど 1 根 | 28/28 |
| 他の全内部区間で V'' は 0 根 | 231/231 |
| 正しい偶奇側で V'' > 0 (中点符号) | 124/124 |
| 誤り偶奇側で V'' < 0 | 107/107 |

系 (帯内): H'' = V'' より correct 区間では H 凸 → 根数 ≤ 2。
Lemma R と併せて、**帯内の非反転区間の根数はちょうど 0 か 2 であることが
構造的に証明**された (K8148 センサスは列挙による同じ結論)。
反転区間は端点極限が逆符号で根数奇数、センサスではちょうど 1。

## 機構と次の課題

部分分数 V = q + Σ r_i/(t−t_i) (q 二次・a = 1/2^fl > 0、
sign r_i = (−1)^i·sign(quad_i) = K8148 side rule と同一符号則) より
V'' = 2a + Σ 2r_i/(t−t_i)³: 最近極項が各区間で正しい符号の支配を持つ
ことが Lemma V の中身で、遠方項上界の評価が全称化への道。
jk=39, 40 は V'' 分子次数 54/57 で 300 秒枠を超え未検証 (次回課題)。
反転区間の「ちょうど 1」の全称証明と 0-vs-2 (侵食則) は未解決。

[キット](../../experiments/caps-root-structure2-20261230/README.md)
