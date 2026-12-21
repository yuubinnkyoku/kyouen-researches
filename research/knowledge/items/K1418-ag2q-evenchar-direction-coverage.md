---
id: K1418
title: "AG(2,2^e) 完全capの方向被覆: 放物線完全性定理 D=q−1、k_all の厳密値 q=4,8,16、および q=32/64/128 境界"
date: 2026-11-29
type: finite-geometry
status: complete
experiment: research/experiments/ag2q-evenchar-direction-coverage-20261129/
declaration: 6ad260fc
kit: 412c81a1
amendment: a6289e25
---

# K1418: 方向被覆 (direction coverage) の構造化

K1416 ②の「GF(2^7) 小完全capはsecant方向129本中31〜127本しか被覆しない」観察 (K1414 レジューム②候補) に対応し、AG(2, 2^e) (e=2..7) の完全capが何個の方向 (平行類) を決定するかを体系化した。

## 結果

1. **放物線定理 [PROVEN]**: 任意の q=2^h (h≥2) で P={(t,t²)} は AG(2,q) の**完全cap** (サイズq) であり、決定方向はちょうど非零slopeの q−1 個 (決定できないのは水平と垂直のちょうど2方向)。初等的証明 (原点通過割線 y=(b/a)x + trace核論法、PROOF.md)。e=2..7 で計算機二重検証。GL(2,q) が方向の順序対上推移的なので、AGL像で「欠落2方向の対」を任意に指定できる。系: k>q の完全capは全方向を被覆 (補題1(b))、k=q での D の下界 q−1 が達成され、「完全 ⟹ 全方向」は偶数qでは偽。
2. **補題1 [PROVEN]**: 方向d未決定 ⟺ d類の各直線が cap と ≤1 点で交わる ⟹ 未決定方向があれば k≤q。決定方向あたりsecantは ≤⌊k/2⌋ 本 ⟹ D≥k−1、全方向被覆には C(k,2)≥q+1。
3. **全数調査 [EXHAUSTIVE]** (AG(2,4), AG(2,8) の全cap列挙、較正: K1408/K1300 と全一致):
   - q=4: 完全4-cap 120個すべて D=3 (=放物線値)・完全6-cap 48個すべて D=5 (全方向)。**k_all(4)=6 厳密**。
   - q=8: 完全6-cap 959,616個すべて D=9 (全方向!)・完全8-cap 20,160個すべて D=7 (=放物線値)・完全10-cap 12,544個すべて D=9。**k_all(8)=6 厳密**。完全cap上でDがkの関数になる (q=4,8)。q=16では崩壊 (greedy終端 k=10 の D∈{15,16,17})。
4. **k_all = 最小の全方向被覆完全cap** (PG転移 D2 に必要な AG witness の最小サイズ、K1413/K1416 接続):
   - q=16: **k_all=9 [EXACT]** (下界=K1410 の min complete cap 9 厳密、上界=検証済み全方向完全9-cap witness)。
   - q=32: **[10,14]** (下界 K1414、上界 K1414 出版14-cap 全方向; 自前witness 15)。
   - q=64: **[13,24]** (下界 Lemma A first-admissible 13、上界 witness 24・二重検証)。
   - q=128: **[18,38]** (下界 18、上界 witness 38・二重検証; K1416 の「38で初めて全方向」観察を独立に裏付け。greedy2 800 restart で ≤37 は見つからず — 探索結果であって非存在ではない)。
5. **終端Dスペクトラ [HEURISTIC]** (seed・参数 out/ 内開示): k=q のgreedy終端は一様に D=q−1 (q16: 1575/1575、q32: 2/2; 放物線値と一致)。q=128 終端 k=39..42 は1方向だけ欠け得る (D=128); k=38 の終端は全方向。

## 開放問題 (PROOF.md §6)

(a) サイズqの完全capは常にちょうど2方向未決定か (q=4,8 で全数・q=16,32 で標本が支持、放物線が達成例)。 (b) 完全capの D の (k,q) 下界で補題1より強いもの (q≤8 は全数で確定済み)。 (c) k_all の q=32/64/128 厳密決定。 (d) q+2 サイズの全方向完全capは偶数qで常に存在するか (q=8,16 で観測) **→ K1419 で肯定的に解決 [PROVEN] (超楕円形切断定理、全偶数qで構成+証明)**。 (e) D の k-決定性が q=4,8 で成り立ち q=16 で崩れる構造的理由。

## 検証

C実装 (zig 0.13.0) 内部witness検証 + 独立Python実装 (log/exp表GF・同一moduliで点ラベル一致): q=4 全サブセット 2^16 全数が per-k 完全cap数・全方向数・D範囲・k_all を完全再現、全witness (q16 k9 / q32 k15 / q64 k24 / q128 k38) arc+complete+全方向 PASS、放物線 e=2..7 PASS。出版後 fresh run: 全出力削除→再生成で 15/15 byte 一致 (FRESH-RUN-OK, verifier ALL PASS)。fetch-back 22/22 git blob sha 一致。

## 備考

- 11x11 空盤・19 central-reply roots・二石root・第三手・S2・全closure class は全時点 UNKNOWN・verdict 不消費 (有限幾何 bookkeeping のみ)。
- 並走レーン (宣言 6d8497ab: q17/q19 k=8 exhaustion・三角形census・leaf-count検証・q≥23 上界) とは主題非重複。K1417 は同レーンのために明け渡し、本itemは K1418。
- 文献チェックは本環境では未実施 (放物線完全capは古典的に知られていた可能性がある; 主張は証明と本repo内の構造接続)。
