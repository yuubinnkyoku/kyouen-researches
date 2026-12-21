# pg25-s4-orbit-structure-20261128 — PG(2,5) s=4 構造addendum残課題3点の解決 (frame明示構成・orbit15-4完全特徴付け・hist同値対の分離不変量)

宣言: research/log/2026-11-28-pg25-s4-orbit-structure-declaration.md。所有セル: K1375 構造addendum レジューム (a)「size-13 軌道の frame からの明示構成・orbit15-4 の特徴付け・line_hist 同値対の分離不変量」。pg25-s4-orbit-census-20261128 (K1375) の直接の続き。他レーン (n11 系・W_24 系・REMO cap16 系・8x29 系) とは非衝突。

定義・記号は K1375 と同一 (s-安全・極大安全・PG(2,5): 31点・直線長6・PGL(3,5) 位数 372,000)。frame = 4-arc (どの3点も共線でない4点)。対角点 = 完全四角形の対辺の交点3点。y の「A,B に対する調和共役」= 直線 AB 上で (A,B;e,y) = -1 なる点 (e の調和共役・一意)。

## 主張 (いずれも PG(2,5) での有限全数計算・一般 q への外挿なし)

### A. size-13 軌道の frame からの明示構成 (K1375 構造addendum「次回課題」の解決)

frame F = {A,B,C,D} に対し、
**S(F) := F ∪ {3対角点} ∪ {各辺上の1点: その辺の対角点の、辺の2 frame点に対する調和共役}**
(6辺ごとに1点・計6点) は 13点の 4-safe 極大集合であり、F ↦ S(F) は **15,500 frame と size-13 軌道 (K1375) の全間の全単射**。さらに各 S の内部の frame (342個ある) のうち S(F')=S を満たすものはちょうど1個。

- 構造: S の 9 本の 4-secant = 6辺 (各: frame 2点+対角点+調和点) + 3対角線 (各: 対角点2点と「対辺の調和点」2点)。K1375 の「S = 対角三角形 + frame + 6点軌道」の 6点軌道 = 6辺の調和点集合と特定済み。
- 証明構造: 正準 frame での 31直線直接検査 (機械) + PGL(3,5) の frame 推移性 + 構成の PGL 同変性 (対角点・調和共役は射影不変量)。加えて 15,500 frame 全件の直接機械検査 (safe+maximal 0失敗・distinct 15,500・出版 dump の size-15,500 mask と双方向完全一致)。
- 検証: JS (construct13.js) と Python アフィンモデル独立実装 (verify_indep.py) の両方で全件 PASS。ラベリング写像 (canonical→affine) の直線像 31/31 fail-closed 検査 PASS・map 済み正準 frame {6,8,16,18} から出版 rep `0x000739e7` が再現。
- 一意性: 全 15,500 S で「S を再現する内部 frame はちょうど1個」を全数確認。

### B. orbit15-4 (15,500個・安定化群 24) の完全特徴付け

直線 ℓ、ℓ 上にない点 v、ℓ の 3点部分集合 X に対し、
**S(ℓ,v,X) := X ∪ ⋃_{y ∈ ℓ∖X} (vy ∖ {v,y})** (vy = v と y を通る直線)
は 15点の 4-safe 極大集合であり、この parametrization は **(ℓ, v, X) 全 15,500 = 31·25·C(6,3) 組と orbit15-4 の全間の全単射** (表現は一意)。

- 構造: ℓ = S の唯一の 3-secant、X = S∩ℓ、v = stab(S) の不動点 (S 外)。3本の 1-secant = {vx : x∈X}、15本の 4-secant = 3直線 vy から v,y を除いた部分が4点ずつ+他。K1375 の「不動点 + 2つの三角形軌道」構造の正体。
- 個数の一致の謎 (15,500 = #4-arcs) は偶然: orbit15-4 側は 31·25·20 という独立な分解。
- 検証: 全 15,500 (ℓ,v,X) が safe+maximal (JS・Python 両方で 0失敗)・distinct 15,500・全て orbit15-4 (dump 全体との軌道割当で確認)・出版 rep `0x006b5f27` が構成される・表現多重数は全て 1。

### C. line_hist 同値対 (15-2 / 15-3) の分離不変量

K1375 で同一 line_hist [0,5,6,7,13] をもつ size-15 の2軌道 (id2: 93,000個・stab 4 / id3: 186,000個・stab 2) は **「S に含まれる conic (6-arc) の個数」で分離される: id2 = 20個、id3 = 22個**。
(PG(2,5) では q 奇なので 6-arc = conic (oval)。)

- 軌道上で定数であること: PGL 同変性による (射影変換は conic を conic に写し軌道内で S を保つ)。機械確認: 各軌道 300 成員サンプル全て 20 / 22。
- 分離する他の不変量: 5-arc 個数 (346 vs 345)・per-point line-profile (各点を通る6直線の S 交差数の multiset)。分離しなかったもの: 3点共線個数 (59/59)・4-arc 個数 (696/696)・4-secant 上の点対個数 (78/78)。
- 検証: JS + Python アフィンモデル (ラベル写像経由) 両方で 20/22 を再現。

## 帰結

- K1375 構造addendum の未解決3点 (size-13 明示構成・orbit15-4 特徴付け・分離不変量) はすべて解決。13軌道のうち特徴付け済みは size-13・15-4・16-2・16-5 の4軌道 (残: 14・15-0・15-1・15-2・15-3・16-0・16-1・16-3・16-4)。
- 補集合双対 (K1365) により size-18 最小DB族 (= size-13 軌道の補) と size-16 最小DB族 (= orbit15-4 の補) も明示構成を継承。
- 有限観察 (全称主張なし): size-13 rep は conic 10個、orbit15-4 rep は conic 20個を含む。

## 手法・較正

1. enum.c (zig cc 0.13.0) を出版コードから再取得し dump を再生成: sha256 `9af9a06a3565520c278aa1b7d91e201d10fc9d67fa366b80508dfa7f8a6dbfc8` (6,351,900 bytes) = 出版 pin と byte一致。個数 13:15,500 / 14:372,000 / 15:604,500 / 16:595,975 完全再現。
2. orbits.js (出版コード) で 13軌道再分類: rep・軌道サイズ・安定化群位数すべて出版 orbits25s4.json と同一。
3. scripts/construct13.js (A)・scripts/char154.js (B+不変量battery)・scripts/check152153.js (C サンプル定数性)・scripts/stab.js (stab 点軌道の記述資料)。
4. scripts/verify_indep.py: アフィンモデル (25+5+1点・独立ラベリング) による独立検証。scripts/labelmap.json との直線像検査 fail-closed。
5. 出力: out/results.json (機械可読)・out/verify_log.txt (全実行生ログ)。

## 開示

- 本実験の探索・検証実行は宣言出版と同一 session 内で先に行われた (scratch)。出版された成果・数値は kit の再実行で byte再現可能 (verify_log.txt 参照)。
- 6.35MB mask dump は非出版 (K1375 と同じく sha pin のみ・enum.c 再実行で再生成可能)。
- 仮番号 K1376 (統合時再採番判定)。

## ファイル

- scripts/: construct13.js / char154.js / check152153.js / verify_indep.py / labelmap.json / stab.js
- out/: results.json / verify_log.txt
- MANIFEST-sha256.txt
- zig 0.13.0 tarball pin: `d45312e61ebcc48032b77bc4cf7fd6915c11fa16e4aad116b66c9468211230ea`
