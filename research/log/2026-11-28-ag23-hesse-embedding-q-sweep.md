# 2026-11-28 AG(2,3) (Hesse配置) PG(2,q) 埋め込み掃引 完了log (高速レーン)

## 鎖

- 宣言: `99c706f388cbd783b5e9764398e5c3006dfaa23f` (`research/log/2026-11-28-ag23-hesse-embedding-q-sweep-declaration.md`・宣言時HEADは直前kit鎖 `fb9c8cc6`系の先端・publish-then-execute・単一オーナー)。
- **宣言前scratch開示**: q=3,4,5,7,8,9,11,13 の掃引を宣言前に実施済み (宣言に記載)。
- 宣言後に出版スクリプト `scripts/ag23_embedding_search.js` を native Node で fresh 実行
  (exit 0・~5.5s)・事前登録値すべて一致してから kit を出版。
- kit + K1383 (仮番号) + 本log: 単一commit (MANIFEST参照)。
- 実験dir: `research/experiments/ag23-hesse-embedding-q-sweep-20261128/`。

## 結果 (事前登録すべて PASS)

- q=3:13 / q=4:280 (K1382較正一致) / q=5:0 / q=7:26,068 / q=8:0 / q=9:98,280 /
  q=11:0 / q=13:3,752,476。
- 計数公式 総数 = m(q)·(q−1)²·q²·(q²+q+1)(q²+q)/432・一様性 (全 (c,g) 対がちょうど m(q) 個)・
  退化解ゼロ・q ≢ 2 mod 3 ⟺ 存在 予想。
- q=7 の総数 26,068 と K1380 の PG(2,7) 三角形数の一致は偶然 (q=4, 9 で不一致)。

## 教訓

- (a) **32bit bitmask は点数>31 (PG(2,7)=57点) で静かに壊れる** (1<<31 が負値になり
  bitcount の while ループが終了しない → 300s timeout・環境リセット1回)。
  K1380の教訓 (JS 32bit mask・点数>31) の再発。q≥7 の盤は配列ベース集合演算に限る。
- (b) 決定的導出 (f,h,i を直線交点で一意に定める) により、探索空間が (q−1)³ に縮み
  q=13 まで数秒で全数掃引できる。錨付き解×推移性計数は PGL(3,q) の
  非共点順序3点対上の推移性と AGL(2,3) の sharp transitivity (432 = 9·8·6) に基づく。
- (c) 環境リセットで作業treeが消えかけたが /home/user/work は残存 (kitは出版済みだったため
  被害ゼロ。宣言前の出版済み成果は GitHub 側に保護される)。

## レジューム (着手前に必ず最新main再取得・hourly並走注意)

- (a) 次候補: ①q=16,17,19 への掃引拡張 (PG(2,16) 273点・構築が律速・長期レーン向き、
  q=16 (≡1 mod 3) は m=2・q=17 (≡2 mod 3) は m=0・q=19 (≡1 mod 3) は m=2 予想の追加検証)。
  ②「q ≢ 2 mod 3 ⟺ 存在」の全称証明 (e の条件が1の原始3乗根を含む多項式に帰着することの
  代数的導出)。③Hesse配置実現可能性の文献照合 (古典的な可能性・予想の新規性確認)。
- (b) 作業tree `/home/user/work/pg24struct/` (pg24 struct kit・hesse/) は環境リセットで
  消滅し得る (kitはmainからMANIFEST shaで再取得可能)。
- (c) 他レーン所有中 (不参入): n11系・closure ladder系・8x29系・W_24/W_22系・REMO系。
- (d) **標準11×11空盤・19 central-reply roots・二石root {60,27}・第三手 {100,108}・
  S2・全closure class は全時点 UNKNOWN・verdict 不消費 (本作業は bookkeeping のみ)。**
