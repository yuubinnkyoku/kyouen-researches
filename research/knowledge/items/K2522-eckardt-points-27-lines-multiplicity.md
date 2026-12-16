---
id: K2522
title: "三次曲面の 27 直線の Eckardt 点: 1 点には高々 3 直線しか通らないので各直線の 10 交点は q+1 点に載り、q ≤ 9 では 3 直線共点が強制される。q=4 では上限がタイトで全 45 有理点が Eckardt 点（二重点 0）。標数 2 では q=16 でも 45・二重点 0、奇標数では q=7/13 とも 18・二重点 81 で、古典的な上限 18 は標数 0 の現象だった。系として q=2/3 に 27 有理直線は存在せず、標数 3 では Fermat 三次が三重平面に崩壊する"
kind: proposition
status: computed
topics: [geometry, verification]
aliases:
- at most three of the 27 lines pass through a point of a cubic surface
- each line of a cubic surface meets ten others, so ten meetings sit on q+1 rational points
- no smooth cubic surface over F_2 or F_3 has all 27 lines rational
- over F_4 every rational point of the Fermat cubic is an Eckardt point
- the Fermat cubic has 45 Eckardt points in characteristic 2 and 18 in odd characteristic
- 27 直線の Eckardt 点と二重点
- 標数 2 と奇標数で Eckardt 点の個数が変わる
relations:
- type: depends_on
  target: K2520
  note: "K2520 が 27 直線 = GQ(2,4) の点、共線 = 交わる、各直線はちょうど 10 本と交わる、盤は srg(27,10,1,5) を確立している。本項はその 135 個の交点がどの有理点に載るかという点レベルの層を扱う"
- type: depends_on
  target: K2521
  note: "K2521 の警告（平面の有理点を数えて交点を代用してはいけない）に従い、本項の交点は直線の点集合の交わりとして計算している。本項は K2521 の C-L 接点とは独立な C-C の層"
- type: related
  target: K2519
  note: "K2519 の cap 多項式 1+27x+216x²+720x³+1080x⁴+648x⁵+72x⁶ は標数 2 の盤でも奇標数の盤でも同じ値になる（本項のゲート cap-spectrum-reproduces-K2520 が 4 体すべてで再現）。つまり cap 多項式は本項の Eckardt 層を見ることができない"
- type: related
  target: K1865
  note: "K1865 の 6-cap 72 個は 27 直線の盤の sixer で、本項の Eckardt 点とは別の層。両方 27 直線から出るが、Eckardt 点は点の側、sixer は cap の側にある"
- type: related
  target: K2489
  note: "K2489 の Schläfli グラフは非共線（交わらない）の側。本項の Eckardt 点は交わる側の重複度で、同じ 45 という数が三接平面（K2523）と Eckardt 点の双方に現れる"
- type: related
  target: K1971
  note: "K1971 の双対辞典は点と直線を入れ替える。本項の「1 点に 3 直線」は双対では「1 平面に 3 直線」になるが、その同値性は本項では成立しない（K2523 が極性を否定）"
artifacts:
- path: research/experiments/w3q-eckardt-20261216/pg3.py
  role: solver
  note: "GF(p^m)、PG(3,q)、RREF 2×4 行列による直線の重複なし列挙（6q⁴ 本の候補を q^4+q^3+2q²+q+1 本に落とす）、Fermat 形式 x³+y³+z³+t³"
- path: research/experiments/w3q-eckardt-20261216/census.py
  role: solver
  note: "交点ごとの m_P = (その点を通る直線数) − 1、三角形、平面に載る 3 直線。平面は全列挙せず 135 の交差対の張る平面だけを候補にする"
- path: research/experiments/w3q-eckardt-20261216/run.py
  role: solver
  note: "113 ゲート。補題・恒等式・強制・標数二分・盤の同型を検査し output/model.json を書く"
- path: research/experiments/w3q-eckardt-20261216/output/model.json
  role: data
  note: "digest は README の Gates 節に記録。elapsed は output/timing.json に分離して artifact を byte 再現可能にした"
- path: research/experiments/w3q-eckardt-20261216/test_eckardt.py
  role: verifier
  note: "30 テスト。体の公理、PG(3,q) の点数と直線数、直線が q+1 点、2 直線は高々 1 点で交わる、Fermat の 27/3/91 本、抽象直線集合での census の手計算較正、空グラフ・完全グラフ・C_5 の cap 多項式、同型判定、相関ソルバの正負の較正"
- path: research/experiments/w3q-eckardt-independent-20261216/output/results.json
  role: verifier
  note: "独立実装（別プロセス・別コード・別の直線表示）。27 直線を係数判定・点判定・手書き閉形式の 3 通りで出し、q=4 で 45 点すべてが m_P=2、q=7 で 18/81、q=13 で 261=81+18+162 まで一致。実装したサブエージェントは 40 分で返答せず中断したが、中断時点の出力は全項目そろっている"
scope: "Fermat 三次 x³+y³+z³+t³ 上の 27 直線を、GF(4)・GF(7)・GF(13)・GF(16) で完全に数え上げた。補題 1（1 点に高々 3 直線）と命題 2（各直線で Σm_P=10、m_P≤2）と系（q≤3 で 27 直線は不可能）と系（q=4 で全点が Eckardt）は一般の滑らかな三次曲面に対する証明。q=7/13/16 の 18/45 は Fermat 三次の有限計算。"
evidence: "補題 1: P を通る直線は P の接平面 T_P に含まれる（直線は曲面に含まれ P を通るので、その接方向は T_P に入る）。T_P ∩ X は 3 次平面曲線なので 4 本以上の直線を含めない。よって m_P ≤ 2。命題 2: 滑らかな三次曲面の各直線はちょうど 10 本の他の直線と交わり、交点は F_q 有理点である（有理直線どうしの交点）。直線の有理点は q+1 個なので Σ_{P∈L} m_P = 10。q=2 では 3 点、q=3 では 4 点で 2·3=6<10、2·4=8<10 となり矛盾。q=4 では 2·5=10 で上限がタイトなので、すべての点で m_P=2。よって T=27·5/3=45、D=0、しかも 45 は曲面の有理点数 q²+7q+1=45 と一致する。計算: q=4 T=45 D=0、q=7 T=18 D=81、q=13 T=18 D=81、q=16 T=45 D=0。いずれも D+3T=135（135 は辺数）と Σ(m_P+1)=27(q+1) を満たす。各直線の m_P の多重集合は q=4 (2,2,2,2,2)、q=7 (1×6,2×2)、q=13 (0×6,1×6,2×2)、q=16 (0×12,2×5)。標数 3 では x³+y³+z³+t³=(x+y+z+t)³ なので零点は平面（重複度 3）で、直線はその平面の全直線: q=3 で 13 本、q=9 で 91 本。"
---

## 命題

滑らかな三次曲面 `X ⊂ PG(3,q)` の 27 直線がすべて `F_q` 有理であるとき、その点レベルの重複度は次の形に縛られる。

**補題 1.** `X` の 1 点を通る直線は高々 3 本。`P` を通る直線は接平面 `T_P` に含まれ、`T_P ∩ X` は 3 次平面曲線だから 4 本以上の直線を含めない。したがって `m_P`（`P` を通る他の直線の本数）は高々 2。

**命題 2.** 各直線 `L` について `Σ_{P ∈ L} m_P = 10`。滑らかな三次曲面の直線はちょうど 10 本の他の直線と交わり、有理直線どうしの交点は有理点だから、10 個の交点は `L` の `q+1` 個の有理点に載る。

**系 3.** `q = 2, 3` では `2(q+1) < 10` なので、27 直線がすべて有理な滑らかな三次曲面は存在しない。**27 直線には `q ≥ 4` が必要**。

**系 4.** `q = 4` では `2·5 = 10` で上限がタイト。したがって各直線の 5 点すべてで `m_P = 2`、つまり `X` の有理点はすべて Eckardt 点で、`T = 27·5/3 = 45`、二重点は 0。

## 計算

| 体 | 標数 | 直線上の点 | Eckardt 点 T | 二重点 D | D+3T |
|---|---|---|---|---|---|
| GF(4) | 2 | 5 | 45 | 0 | 135 |
| GF(7) | 7 | 8 | 18 | 81 | 135 |
| GF(13) | 13 | 14 | 18 | 81 | 135 |
| GF(16) | 2 | 17 | 45 | 0 | 135 |

**個数を決めているのは `q` ではなく標数である。** 標数 2 の 2 体（`q=4` と `q=16`）がともに 45 で二重点 0、奇標数の 2 体（`q=7` と `q=13`）がともに 18 で二重点 81。`q=4` の 45 は系 4 で強制されるが、`q=16` の 45 は強制されない（`2·17 = 34 > 10`）。したがって 45 という値は `q=4` の偶然ではなく標数 2 の現象である。

## 古典的な上限 18 との関係

Fermat 三次の Eckardt 点は古典的に 18 個で、18 は滑らかな三次曲面の Eckardt 点数の上限でもある。本項の `q=7` と `q=13` はその 18 を再現する（各直線に 2 個ずつ、`18·3/27 = 2`）。**標数 2 ではこの上限が成り立たない**（45 個）。ただし本項は「`q=7/13` の 18 個が古典的な 18 個の還元である」ことを証明していない。個数と各直線上の配置が一致するという状況証拠までである。

## 見えない層

4 体すべてで交わりグラフは `srg(27,10,1,5)`（27 頂点、次数 10、135 辺すべてで `λ=1`、三角形 45）で、しかも明示的な同型写像が artifact に入っている。したがって cap 多項式は 4 体で同一（`K2519`/`K2520` の `1+27x+216x²+720x³+1080x⁴+648x⁵+72x⁶`）。**すべての点が Eckardt 点である盤と 18 個しかない盤が、cap 多項式では区別できない。**

## 限界

- `q=7/13/16` の値は Fermat 三次に限る。一般の滑らかな三次曲面で標数が個数を決めるかは分からない。
- 標数 2 で 45 になる機構は未解明。極性（相関）による説明は `K2523` で否定された。
- `q=11` など 27 直線を持たない体は対象外（`q ≡ 1 mod 3` でないと Fermat は 3 本しか持たない）。

## 先行研究（丸 126 の監査で判明）

本書の「標数 2 で 45、奇標数で 18、古典的な上限 18 は標数 0 の現象」は**再発見**であって新規ではない。Hirschfeld, *Finite Projective Spaces of Three Dimensions* (1985) と Huybrechts, *The Geometry of Cubic Hypersurfaces* (CUP 2023) §3.8 が「標数 2 では 45 が到達され、他の標数では上限は 18」と述べており、Dolgachev–Duncan arXiv:1712.01167 の Table 5 は行 C₁₈（p≠3）と行 C₄₅（p=2）を持ち、「p≠2 なら各直線は ℰ の点をちょうど 2 個、p=2 なら 5 個」という profile まで一致する。同論文 Lemma 5.3 は F₄ で 45 Eckardt 点が X の全点であることを述べる。標数 2 で全 45 平面が星になることは Kadyrsizova–Kenkel–Page–Singh–Smith–Vraciu–Witt arXiv:2007.12018 Cor. 5.2（triangle-free ⟺ 非 Frobenius 分裂、Fermat のみ）と同値である。本項の計算は 4 体での再現と、q ≤ 3 の不可能性・q=4 の強制という初等的な補題に価値があるが、45/18/81 を新しい数として引用してはいけない。理由の特定は K2524 が担う。
