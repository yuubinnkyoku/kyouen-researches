# w88b: k=4..7 類別準多項式の記号導出と最小周期の厳密確定(+ k=8/9 の独立再現)

日: 2026-12-03 (レーン: 高速/w88b、K item: K1564)

## 何をしたか

K1560 の定理A(w87.js `closedNumerators`、一般 k)を出発点とし、
k ∈ {4,5,6,7} の素数上の類別有理係数多項式を BigInt 恒等演算で記号構成し、
modulus M の全約数について類間多項式比較を行って**最小周期を witness 付きで厳密確定**した。
k=8/9 は同じ pipeline で走らせた**独立実装による K1562 の再現**(168/336/504/1008・distinct 16/24/24・24/32/32 完全一致)。
k=4 では記号経路が K1563 の C24 定数を完全再現し、K1560(類解析)と K1563(指標和)の相互検証となる。

## 主結果(定理 P′、詳細は proof.md)

| k | N^PGL: M → exact period | N^PSL: M → exact | G_split: M → exact |
|---|---|---|---|
| 4 | 12 → **3** | 24 → **24** | 24 → **24** |
| 5 | 60 → **60** | 120 → **120** | 120 → **120** |
| 6 | 60 → **60** | 120 → **120** | 120 → **120** |
| 7 | 210 → **105** (parity note) | 420 → **420** | 420 → **420** |
| 8 | 168 → **168** (K1562 一致) | 336 → **336** | 336 → **336** |
| 9 | 504 → **504** (K1562 一致) | 1008 → **1008** | 1008 → **1008** |

- k=7 NPGL の 105 は「素数はすべて奇」による parity 同一視 (105 = 210/2) で成り立つ真の周期。
  210 の偶約数はすべて witness で block 済み。意味的な主張は「q mod 105 でちょうど決まる(奇類 mod 210 と同一視)」。
- distinct 類多項式数: NPGL 2/8/8/8/16/24、N^PSL = G_split 8/12/12/16/24/32 (k=4..9)。
  N^PSL と G_split は k=4..9 のすべてで最小周期が一致(観察)。
- **補題 M(merge profile、全 k ≥ 4 で証明)**: d 項の類依存性は
  d=2・項なし・(d ∈ {3,4,6} かつ k = d)で類非依存、それ以外は μ(d) = d。
  系として NPGL(k,・) の正確周期は M*_pgl(k) = lcm{μ(d)} の約数。
  k=4..9 で等号を witness で確定。k ≥ 10 は上界のみ確定
  (10: 360, 11: 990, 12: 660, 13: 1716, 14: 1092, 15: 2730, 16: 1680)。

## ファイル

- `proof.md` — 証明(§0 設定・§1 類別多項式性補題・§2 定理P′ と witness 法・§3 構造メモ・§4 検証5系統・§5 限界)
- `w88b.js` — 検証器。モード: `self`(k=4 C24 制御)/ `periods` / `witnesses`(全約数の全 witness)/ `validate <limit>` / `dump`(全類多項式 JSON)/ `tables`
- `census4567.js` — 全列挙 census との鎖(閉形式 = 記号多項式 = 軌道全列挙)
- `outputs/periods-k4-k9.txt` — periods 出力(vacuous 判定つき)
- `outputs/witnesses-full.txt` — 全 (k, 関数, 約数T) の witness 全記録(293 件の block)
- `outputs/validate-200000.txt` — 全素数 4<q≤2×10⁵ × k=4..9 × 3関数 = 323,652 評価、不一致 0
- `outputs/census-k4567.txt` — k=4..7 × q∈{11,13,17,19} の census 鎖(16体 ALL OK)
- `outputs/census-crosscheck.txt` — k=8/9 × q∈{11,13} の census 鎖(4体 ALL OK)
- `outputs/distinct-counts.txt` — 類数・distinct 数・exact period の表
- `outputs/class-polys-k4-k9.json` — 全類多項式(k=4..9、6関数、全類)
- `outputs/tables-sample.txt` — 代表類の多項式見本

## 実行方法

```sh
node w88b.js self          # k=4 制御: C24 完全再現の確認
node w88b.js periods       # k=4..9 全関数の exact period と witness
node w88b.js witnesses     # 全約数の完全 witness 記録
node w88b.js validate 200000
node w88b.js dump          # 全類多項式 JSON
node census4567.js         # census 鎖(k=4..7)
```

依存: `w87.js`(K1560 の検証器、`research/experiments/w87-k89-burnside-20261203/` から本 dir に複製して同梱)。

## 教訓(実装)

`cntNs` の係数配列で `[0,+1,−1]`(= −q²+q)と `[0,−1,+1]`(= q²−q)を取り違える符号バグが
k=4 の C24 制御で即座に検出された。**既知の閉形式を制御に使う pipeline の有効性**を示す。
